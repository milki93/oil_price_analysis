"""
Run Bayesian change point analysis on Brent oil price data.
"""
import os
import sys
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from src.oil_analysis.bayesian import BayesianChangePointDetector
from src.oil_analysis.data_loader import load_oil_prices, preprocess_data

def main():
    """Run the Bayesian change point analysis."""
    print("Starting Bayesian change point analysis...")
    
    # Create output directory
    output_dir = project_root / 'reports' / 'figures' / 'bayesian'
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Load and preprocess data
    print("Loading and preprocessing data...")
    df_prices = load_oil_prices()
    df_prices = preprocess_data(df_prices)
    
    # Use log returns for better numerical stability
    log_returns = np.log(df_prices['Price']).diff().dropna()
    
    # Initialize and fit the model
    print("Fitting Bayesian change point model (this may take a while)...")
    detector = BayesianChangePointDetector(n_changepoints=5)
    detector.fit(log_returns, n_samples=1000, tune=500)
    
    # Get and display change points
    change_points = detector.get_change_points()
    print("\nDetected change points:")
    for i, cp in enumerate(change_points, 1):
        print(f"{i}. {cp['date'].strftime('%Y-%m-%d')} - "
              f"Mean before: {cp['mean_before']:.4f}, "
              f"After: {cp['mean_after']:.4f}")
    
    # Plot results
    print("\nGenerating plots...")
    plt.figure(figsize=(14, 7))
    
    # Plot log returns
    plt.subplot(2, 1, 1)
    plt.plot(log_returns.index, log_returns.values, 'b-', alpha=0.7, label='Log Returns')
    for cp in change_points:
        plt.axvline(x=cp['date'], color='r', linestyle='--', alpha=0.7)
    plt.title('Log Returns with Change Points', fontsize=14)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # Plot cumulative returns with change points
    plt.subplot(2, 1, 2)
    cum_returns = log_returns.cumsum()
    plt.plot(cum_returns.index, cum_returns.values, 'g-', alpha=0.7, label='Cumulative Returns')
    for cp in change_points:
        plt.axvline(x=cp['date'], color='r', linestyle='--', alpha=0.7)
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
    import numpy as np  # Import here to avoid circular imports
    main()
