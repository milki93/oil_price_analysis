"""
Analysis module for oil price data.
"""
from typing import Tuple, Dict, List
import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller
import ruptures as rpt
from statsmodels.tsa.seasonal import seasonal_decompose

def test_stationarity(series: pd.Series, window: int = 252) -> Dict:
    """
    Test the stationarity of a time series using the Augmented Dickey-Fuller test.
    
    Args:
        series: Time series data
        window: Rolling window size for statistics
        
    Returns:
        Dictionary containing test results
    """
    # Calculate rolling statistics
    rolmean = series.rolling(window=window).mean()
    rolstd = series.rolling(window=window).std()
    
    # Perform Dickey-Fuller test
    result = adfuller(series.dropna(), autolag='AIC')
    
    # Format results
    test_results = {
        'test_statistic': result[0],
        'p_value': result[1],
        'critical_values': result[4],
        'is_stationary': result[1] < 0.05  # 95% confidence level
    }
    
    return test_results

def detect_change_points(
    series: pd.Series, 
    model: str = 'rbf',
    pen: float = 3.0,
    min_size: int = 30
) -> List[pd.Timestamp]:
    """
    Detect change points in a time series using the PELT algorithm.
    
    Args:
        series: Time series data with datetime index
        model: Cost function model ('l1', 'l2', 'rbf', etc.)
        pen: Penalty parameter (higher = fewer change points)
        min_size: Minimum segment length
        
    Returns:
        List of detected change point timestamps
    """
    # Convert to numpy array for ruptures
    signal = series.values.reshape(-1, 1)
    
    # Initialize and fit the model
    algo = rpt.Pelt(model=model, min_size=min_size).fit(signal)
    
    # Detect change points
    result = algo.predict(pen=pen)
    
    # Convert indices to timestamps
    change_points = [series.index[i-1] for i in result[:-1]]  # -1 because result includes len(series)
    
    return change_points

def analyze_seasonality(
    df: pd.DataFrame, 
    period: int = 252,  # Trading days in a year
    model: str = 'additive'
) -> Dict:
    """
    Analyze seasonal components of the time series.
    
    Args:
        df: DataFrame with datetime index and 'Price' column
        period: Seasonal period
        model: 'additive' or 'multiplicative'
        
    Returns:
        Dictionary with decomposition results
    """
    # Ensure the index is datetime
    if not isinstance(df.index, pd.DatetimeIndex):
        df = df.set_index('Date')
    
    # Handle missing values
    series = df['Price'].dropna()
    
    # Perform seasonal decomposition
    decomposition = seasonal_decompose(
        series, 
        period=period, 
        model=model,
        extrapolate_trend='freq'
    )
    
    # Calculate seasonal strength
    residual = decomposition.resid.dropna()
    seasonal_strength = max(0, 1 - (residual.var() / series.var()))
    
    return {
        'trend': decomposition.trend,
        'seasonal': decomposition.seasonal,
        'residual': residual,
        'seasonal_strength': seasonal_strength,
        'model': model
    }

def calculate_volatility(
    df: pd.DataFrame,
    window: int = 30,
    annualize: bool = True
) -> pd.Series:
    """
    Calculate rolling volatility of returns.
    
    Args:
        df: DataFrame with 'Returns' column
        window: Rolling window size in days
        annualize: Whether to annualize the volatility
        
    Returns:
        Series containing volatility values
    """
    if 'Returns' not in df.columns:
        raise ValueError("DataFrame must contain 'Returns' column")
    
    volatility = df['Returns'].rolling(window=window).std()
    
    if annualize:
        # Assuming 252 trading days in a year
        volatility = volatility * np.sqrt(252)
    
    return volatility
