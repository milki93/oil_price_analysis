"""
Oil Price Analysis Package

This package provides tools for analyzing Brent crude oil prices,
including time series analysis, change point detection, and event impact analysis.
"""

__version__ = "0.1.0"

from .data_loader import load_data, preprocess_data
from .visualization import plot_price_timeline, plot_volatility, plot_returns_distribution
from .analysis import (
    test_stationarity,
    detect_change_points,
    analyze_seasonality,
    calculate_volatility
)

__all__ = [
    'load_data',
    'preprocess_data',
    'plot_price_timeline',
    'plot_volatility',
    'plot_returns_distribution',
    'test_stationarity',
    'detect_change_points',
    'analyze_seasonality',
    'calculate_volatility'
]
