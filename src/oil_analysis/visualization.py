"""
Visualization module for oil price analysis.
"""
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Optional, List

# Set style
plt.style.use('ggplot')
sns.set_palette('viridis')

def plot_price_timeline(
    df_prices: pd.DataFrame, 
    df_events: pd.DataFrame, 
    save_path: Optional[str] = None,
    figsize: tuple = (16, 8)
) -> None:
    """
    Plot oil prices with major events marked.
    
    Args:
        df_prices: DataFrame with price data
        df_events: DataFrame with events data
        save_path: Path to save the figure (optional)
        figsize: Figure size
    """
    plt.figure(figsize=figsize)
    
    # Plot price
    plt.plot(df_prices['Date'], df_prices['Price'], 'b-', 
             label='Brent Crude Price', alpha=0.7)
    
    # Add events
    for _, event in df_events.iterrows():
        plt.axvline(x=event['event_date'], color='r', 
                   linestyle='--', alpha=0.7)
        plt.text(event['event_date'], df_prices['Price'].max() * 0.95, 
                f"{event['event_type']}\n{event['event_date'].strftime('%Y-%m')}", 
                rotation=90, va='top', ha='right', fontsize=8,
                bbox=dict(facecolor='white', alpha=0.8, edgecolor='none'))
    
    plt.title('Brent Crude Oil Prices with Major Events', fontsize=16)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Price (USD)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend(loc='upper left')
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Figure saved to {save_path}")
    
    plt.close()

def plot_volatility(
    df: pd.DataFrame, 
    window: int = 30,
    save_path: Optional[str] = None,
    figsize: tuple = (14, 6)
) -> None:
    """
    Plot rolling volatility of returns.
    
    Args:
        df: DataFrame with price data
        window: Rolling window size in days
        save_path: Path to save the figure (optional)
        figsize: Figure size
    """
    plt.figure(figsize=figsize)
    
    # Calculate rolling volatility if not exists
    if 'Volatility_30D' not in df.columns:
        df['Volatility_30D'] = df['Returns'].rolling(window=window).std() * np.sqrt(252)
    
    # Plot
    plt.plot(df['Date'], df['Volatility_30D'], 'b-', 
             label=f'{window}-Day Rolling Volatility')
    
    plt.title(f'Annualized {window}-Day Rolling Volatility', fontsize=16)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Annualized Volatility', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.close()

def plot_returns_distribution(
    df: pd.DataFrame,
    save_path: Optional[str] = None,
    figsize: tuple = (12, 6)
) -> None:
    """
    Plot distribution of returns.
    
    Args:
        df: DataFrame with returns data
        save_path: Path to save the figure (optional)
        figsize: Figure size
    """
    plt.figure(figsize=figsize)
    
    # Plot histogram with KDE
    sns.histplot(df['Returns'].dropna(), kde=True, 
                bins=100, color='skyblue')
    
    # Add vertical line at mean
    mean_return = df['Returns'].mean()
    plt.axvline(mean_return, color='red', linestyle='--', 
                label=f'Mean: {mean_return:.4f}')
    
    plt.title('Distribution of Daily Returns', fontsize=16)
    plt.xlabel('Daily Return', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.close()
