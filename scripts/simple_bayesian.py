"""
Simple Bayesian change point detection for oil price analysis.
"""
import os
import sys
import numpy as np
import pandas as pd
import pymc as pm
import arviz as az
import matplotlib.pyplot as plt
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from src.oil_analysis.data_loader import load_data, preprocess_data

def detect_change_points(series, n_changepoints=1, n_samples=1000, tune=500):
    """Detect change points using Bayesian inference."""
    n_obs = len(series)
    
    with pm.Model() as model:
        # Prior for single change point location
        tau = pm.DiscreteUniform('tau', lower=0, upper=n_obs-1)
        
        # Priors for mean and standard deviation before and after change
        mu1 = pm.Normal('mu1', mu=0, sigma=10)
        mu2 = pm.Normal('mu2', mu=0, sigma=10)
        sigma = pm.HalfNormal('sigma', sigma=1)
        
        # Create piecewise constant mean function
        mu_piecewise = pm.math.switch(tau > np.arange(n_obs), mu1, mu2)
        
        # Likelihood
        likelihood = pm.Normal('y', mu=mu_piecewise, sigma=sigma, observed=series.values)
        
        # Sample from the posterior
        trace = pm.sample(
            n_samples,
            tune=tune,
            target_accept=0.9,
            return_inferencedata=True,
            progressbar=True,
            random_seed=42
        )
    
    return trace, model

def main():
    """Run the Bayesian change point analysis."""
    print("Starting Bayesian change point analysis...")
    
    # Create output directory
    output_dir = project_root / 'reports' / 'figures' / 'bayesian'
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Load and preprocess data
    print("Loading and preprocessing data...")
    df_prices, _ = load_data()  # We only need the prices for this analysis
    df_prices = preprocess_data(df_prices)
    
    # Use log returns for better numerical stability, preserving the date index
    log_returns = pd.Series(
        np.log(df_prices['Price']).diff().dropna().values,
        index=df_prices.index[1:],  # Skip first row due to diff()
        name='LogReturns'
    )
    
    # Run Bayesian change point detection
    print("Running Bayesian change point detection (this may take a while)...")
    trace, model = detect_change_points(
        log_returns, 
        n_changepoints=5,
        n_samples=1000,
        tune=500
    )
    
    # Get change point samples
    tau_samples = trace.posterior['tau'].values.flatten()
    
    # Get the most probable change points (top 5)
    tau_most_probable = int(np.median(tau_samples))
    
    # Get the dates corresponding to the change points
    change_dates = []
    if tau_most_probable < len(log_returns):
        change_point_idx = log_returns.index[tau_most_probable]
        # Get the actual date from the original dataframe
        change_date = df_prices.loc[change_point_idx, 'Date']
        change_dates = [{
            'date': change_date.strftime('%Y-%m-%d'),
            'type': 'bayesian',
            'description': 'Detected regime change',
            'impact': 'High'  # Placeholder - could be calculated
        }]
    
    print("\nDetected change points:")
    for i, cp in enumerate(change_dates, 1):
        print(f"{i}. {cp['date']} - {cp['description']}")
    
    # Save change points to JSON for the dashboard
    output_json = output_dir / 'change_points.json'
    with open(output_json, 'w') as f:
        import json
        json.dump(change_dates, f, indent=2)
    print(f"Change points saved to: {output_json}")
    
    # Plot results
    print("\nGenerating plots...")
    plt.figure(figsize=(14, 10))
    
    # Convert change points to datetime for plotting
    change_dates_dt = [pd.to_datetime(cp['date']) for cp in change_dates]
    
    # Plot 1: Log returns with change points
    plt.subplot(2, 1, 1)
    plt.plot(log_returns.index, log_returns.values, 'b-', alpha=0.7, label='Log Returns')
    for date in change_dates_dt:
        plt.axvline(x=date, color='r', linestyle='--', alpha=0.7)
    plt.title('Log Returns with Change Points', fontsize=14)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Plot 2: Cumulative returns with change points
    plt.subplot(2, 1, 2)
    cum_returns = log_returns.cumsum()
    plt.plot(cum_returns.index, cum_returns.values, 'g-', alpha=0.7, label='Cumulative Returns')
    for date in change_dates_dt:
        plt.axvline(x=date, color='r', linestyle='--', alpha=0.7)
    plt.title('Cumulative Log Returns with Change Points', fontsize=14)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    
    # Save the figure
    output_path = output_dir / 'bayesian_change_points.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\nAnalysis complete! Results saved to: {output_path}")
    
    # Show the plot
    plt.show()

if __name__ == "__main__":
    main()
