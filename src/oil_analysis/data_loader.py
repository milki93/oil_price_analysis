"""
Data loading and preprocessing module for oil price analysis.
"""
import os
import numpy as np
import pandas as pd
from typing import Tuple

def load_data() -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Load oil price and events data.
    
    Returns:
        Tuple containing:
            - df_prices: DataFrame with price data
            - df_events: DataFrame with events data
    """
    # Get the directory of the current file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(os.path.dirname(current_dir), '..', 'data', 'raw')
    
    # Load price data
    prices_path = os.path.join(data_dir, 'BrentOilPrices.csv')
    df_prices = pd.read_csv(prices_path, parse_dates=['Date'], dayfirst=True)
    df_prices = df_prices.sort_values('Date').reset_index(drop=True)
    
    # Load events data
    events_path = os.path.join(data_dir, 'oil_events_sample.csv')
    df_events = pd.read_csv(events_path, parse_dates=['event_date'])
    
    return df_prices, df_events

def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Preprocess the oil price data.
    
    Args:
        df: Raw price DataFrame
        
    Returns:
        Processed DataFrame with additional features
    """
    df = df.copy()
    
    # Add time-based features
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Quarter'] = df['Date'].dt.quarter
    
    # Calculate returns and volatility
    df['Returns'] = df['Price'].pct_change()
    df['Log_Returns'] = np.log(df['Price'] / df['Price'].shift(1))
    df['Volatility_30D'] = df['Returns'].rolling(window=30).std() * np.sqrt(252)  # Annualized
    
    return df
