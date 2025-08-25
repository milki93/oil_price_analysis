"""
Advanced Bayesian change point detection for oil price analysis with multiple change points.
"""
import os
import sys
import numpy as np
import pandas as pd
import pymc as pm
import arviz as az
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import List, Tuple, Dict, Any

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from src.oil_analysis.data_loader import load_data, preprocess_data

def detect_multiple_change_points(series: pd.Series, n_changepoints: int = 3, 
                               n_samples: int = 2000, tune: int = 1000) -> Dict[str, Any]:
    """
    Detect multiple change points using Bayesian inference with a Poisson process.
    
    Args:
        series: Time series data
        n_changepoints: Maximum number of change points to detect
        n_samples: Number of MCMC samples
        tune: Number of tuning steps
        
    Returns:
        Dictionary containing model results and change point information
    """
    n_obs = len(series)
    
    with pm.Model() as model:
        # Prior for number of change points (truncated Poisson)
        n_cp = pm.DiscreteUniform('n_cp', lower=0, upper=n_changepoints)
        
        # Uniform prior for change point locations
        tau = pm.Uniform('tau', lower=0, upper=n_obs-1, shape=n_changepoints)
        
        # Sort the change points using numpy's sort
        tau_sorted = pm.Deterministic('tau_sorted', pm.math.swapaxes(pm.math.sort(tau, axis=0), 0, 1))
        
        # Priors for mean and standard deviation before and after changes
        mu = pm.Normal('mu', mu=0, sigma=1, shape=n_changepoints + 1)
        sigma = pm.HalfNormal('sigma', sigma=1, shape=n_changepoints + 1)
        
        # Create piecewise constant mean function
        mu_piecewise = pm.math.zeros(n_obs)
        
        # First segment
        mask = np.arange(n_obs) < tau_sorted[0]
        mu_piecewise = pm.math.set_subtensor(mu_piecewise[mask], mu[0])
        
        # Middle segments
        for i in range(1, n_changepoints):
            mask = (np.arange(n_obs) >= tau_sorted[i-1]) & (np.arange(n_obs) < tau_sorted[i])
            mu_piecewise = pm.math.set_subtensor(mu_piecewise[mask], mu[i])
        
        # Last segment
        mask = np.arange(n_obs) >= tau_sorted[-1]
        mu_piecewise = pm.math.set_subtensor(mu_piecewise[mask], mu[-1])
        
        # Likelihood
        likelihood = pm.Normal('y', mu=mu_piecewise, 
                             sigma=sigma[0],  # Single sigma for simplicity
                             observed=series.values)
        
        # Sample from the posterior
        trace = pm.sample(
            n_samples,
            tune=tune,
            target_accept=0.95,  # Increased for better mixing
            return_inferencedata=True,
            progressbar=True,
            random_seed=42,
            cores=4,
            chains=4
        )
    
    return {
        'trace': trace,
        'model': model,
        'series': series
    }

def analyze_change_points(results: Dict[str, Any], df_prices: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze and format the change point results.
    
    Args:
        results: Dictionary containing model results
        df_prices: Original price DataFrame for date reference
        
    Returns:
        DataFrame with change point analysis
    """
    trace = results['trace']
    series = results['series']
    
    # Get posterior samples of change points
    tau_samples = trace.posterior['tau_sorted'].values.reshape(-1, 3)  # 3 is max n_changepoints
    
    # Get most probable number of change points
    n_cp_samples = trace.posterior['n_cp'].values.flatten()
    n_cp_most_probable = int(np.argmax(np.bincount(n_cp_samples.astype(int))))
    
    # Get most probable change points
    cp_indices = []
    for i in range(n_cp_most_probable):
        cp_idx = int(np.median(tau_samples[:, i]))
        if cp_idx < len(series):
            # Get the date from the original dataframe
            date_idx = series.index[cp_idx]
            cp_date = df_prices.loc[date_idx, 'Date']
            
            # Get price before and after change
            window = 30  # days
            before_window = series.iloc[max(0, cp_idx-window):cp_idx]
            after_window = series.iloc[cp_idx:min(len(series), cp_idx+window)]
            
            cp_indices.append({
                'index': cp_idx,
                'date': cp_date,
                'mean_before': before_window.mean(),
                'mean_after': after_window.mean(),
                'volatility_before': before_window.std(),
                'volatility_after': after_window.std(),
                'price_before': df_prices.loc[date_idx-1, 'Price'],
                'price_after': df_prices.loc[date_idx, 'Price'],
                'price_change_pct': (df_prices.loc[date_idx, 'Price'] / df_prices.loc[date_idx-1, 'Price'] - 1) * 100
            })
    
    return pd.DataFrame(cp_indices)

def plot_results(results: Dict[str, Any], change_points: pd.DataFrame, 
                output_path: str = None) -> None:
    """
    Plot the time series with change points and model parameters.
    
    Args:
        results: Dictionary containing model results
        change_points: DataFrame with change point information
        output_path: Path to save the figure (optional)
    """
    trace = results['trace']
    series = results['series']
    
    # Create figure with subplots
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 16), 
                                       gridspec_kw={'height_ratios': [3, 1, 1]})
    
    # Plot 1: Time series with change points
    ax1.plot(series.index, series.values, 'b-', alpha=0.7, label='Log Returns')
    for _, cp in change_points.iterrows():
        ax1.axvline(x=cp['date'], color='r', linestyle='--', 
                   alpha=0.7, label=f"Change: {cp['date'].strftime('%Y-%m-%d')}")
    ax1.set_title('Log Returns with Bayesian Change Points', fontsize=14)
    ax1.legend()
    ax1.grid(True, linestyle='--', alpha=0.7)
    
    # Plot 2: Posterior of number of change points
    n_cp_samples = trace.posterior['n_cp'].values.flatten()
    sns.histplot(n_cp_samples, discrete=True, ax=ax2)
    ax2.set_xlabel('Number of Change Points')
    ax2.set_ylabel('Count')
    ax2.set_title('Posterior Distribution of Number of Change Points')
    ax2.grid(True, linestyle='--', alpha=0.7)
    
    # Plot 3: Posterior of change point locations
    for i in range(3):  # For up to 3 change points
        if f'tau_sorted_dim_0' in trace.posterior and i < trace.posterior['tau_sorted'].shape[-1]:
            sns.kdeplot(trace.posterior['tau_sorted'].values[..., i].flatten(), 
                       ax=ax3, label=f'CP {i+1}')
    ax3.set_xlabel('Time Index')
    ax3.set_ylabel('Density')
    ax3.set_title('Posterior Distributions of Change Point Locations')
    ax3.legend()
    ax3.grid(True, linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
    
    plt.close()

def main():
    """Run the advanced Bayesian change point analysis."""
    print("Starting advanced Bayesian change point analysis...")
    
    # Create output directory
    output_dir = project_root / 'reports' / 'figures' / 'bayesian'
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Load and preprocess data
    print("Loading and preprocessing data...")
    df_prices, df_events = load_data()
    df_prices = preprocess_data(df_prices)
    
    # Use log returns for better numerical stability
    log_returns = pd.Series(
        np.log(df_prices['Price']).diff().dropna().values,
        index=df_prices.index[1:],  # Skip first row due to diff()
        name='LogReturns'
    )
    
    # Run Bayesian change point detection
    print("Running Bayesian change point detection (this may take a while)...")
    results = detect_multiple_change_points(
        log_returns,
        n_changepoints=3,  # Look for up to 3 change points
        n_samples=2000,
        tune=1000
    )
    
    # Analyze results
    print("\nAnalyzing results...")
    change_points = analyze_change_points(results, df_prices)
    
    # Print results
    print("\nDetected change points:")
    for i, (_, cp) in enumerate(change_points.iterrows(), 1):
        print(f"\nChange Point {i}:")
        print(f"- Date: {cp['date'].strftime('%Y-%m-%d')}")
        print(f"- Price: ${cp['price_after']:.2f} (Change: {cp['price_change_pct']:+.2f}%)")
        print(f"- Mean Return Before: {cp['mean_before']:.4f}")
        print(f"- Mean Return After: {cp['mean_after']:.4f}")
        print(f"- Volatility Before: {cp['volatility_before']:.4f}")
        print(f"- Volatility After: {cp['volatility_after']:.4f}")
    
    # Generate and save plots
    print("\nGenerating plots...")
    plot_path = output_dir / 'advanced_bayesian_change_points.png'
    plot_results(results, change_points, output_path=str(plot_path))
    
    # Save results to CSV
    results_path = output_dir / 'change_point_analysis.csv'
    change_points.to_csv(results_path, index=False)
    
    print(f"\nAnalysis complete! Results saved to:")
    print(f"- Plots: {plot_path}")
    print(f"- Data: {results_path}")

if __name__ == "__main__":
    main()
