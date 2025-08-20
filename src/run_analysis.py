#!/usr/bin/env python3
"""
Main script for running oil price analysis.
"""
import os
import pandas as pd
import numpy as np
from oil_analysis import (
    load_data, 
    preprocess_data,
    plot_price_timeline,
    plot_volatility,
    plot_returns_distribution,
    test_stationarity,
    detect_change_points,
    analyze_seasonality
)

def setup_directories() -> str:
    """Create necessary directories and return reports path."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    reports_dir = os.path.join(base_dir, 'reports', 'figures')
    os.makedirs(reports_dir, exist_ok=True)
    return reports_dir

def main():
    """Main analysis function."""
    print("Starting oil price analysis...")
    reports_dir = setup_directories()
    
    # Load and preprocess data
    print("\n1. Loading and preprocessing data...")
    df_prices, df_events = load_data()
    df_prices = preprocess_data(df_prices)
    
    # Basic info
    print(f"\n2. Data Overview:")
    print(f"   - Time period: {df_prices['Date'].min().date()} to {df_prices['Date'].max().date()}")
    print(f"   - Total trading days: {len(df_prices)}")
    print(f"   - Average price: ${df_prices['Price'].mean():.2f}")
    print(f"   - Maximum price: ${df_prices['Price'].max():.2f}")
    print(f"   - Minimum price: ${df_prices['Price'].min():.2f}")
    
    # Stationarity test
    print("\n3. Testing stationarity...")
    stationarity = test_stationarity(df_prices.set_index('Date')['Price'])
    print(f"   - p-value: {stationarity['p_value']:.4f}")
    print(f"   - Is stationary? {'Yes' if stationarity['is_stationary'] else 'No'}")
    
    # Change point detection
    print("\n4. Detecting change points...")
    change_points = detect_change_points(df_prices.set_index('Date')['Price'])
    print(f"   - Detected {len(change_points)} change points")
    for i, cp in enumerate(change_points, 1):
        print(f"     {i}. {cp.strftime('%Y-%m-%d')}")
    
    # Generate visualizations
    print("\n5. Generating visualizations...")
    plot_price_timeline(
        df_prices, 
        df_events,
        save_path=os.path.join(reports_dir, 'price_timeline.png')
    )
    
    plot_volatility(
        df_prices,
        save_path=os.path.join(reports_dir, 'volatility.png')
    )
    
    plot_returns_distribution(
        df_prices,
        save_path=os.path.join(reports_dir, 'returns_distribution.png')
    )
    
    print(f"\nAnalysis complete! Visualizations saved to: {reports_dir}")

if __name__ == "__main__":
    main()
