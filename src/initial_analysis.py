import os
import pandas as pd
import matplotlib.pyplot as plt
import ruptures as rpt
import numpy as np
from datetime import datetime
import seaborn as sns

# Set style for better-looking plots
plt.style.use('ggplot')
sns.set_theme(style="whitegrid")
sns.set_palette('viridis')

# Get the base directory of the project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define paths
REPORTS_FIGURES_DIR = os.path.join(BASE_DIR, 'reports', 'figures')
DATA_PROCESSED_DIR = os.path.join(BASE_DIR, 'data', 'processed')

# Ensure directories exist
os.makedirs(REPORTS_FIGURES_DIR, exist_ok=True)
os.makedirs(DATA_PROCESSED_DIR, exist_ok=True)

def load_and_prepare_data():
    """Load and prepare the oil price and events data."""
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Load the price data
    prices_path = os.path.join(script_dir, '..', 'data', 'raw', 'BrentOilPrices.csv')
    df_prices = pd.read_csv(prices_path, parse_dates=['Date'], dayfirst=True)
    
    # Sort by date to ensure correct time series
    df_prices = df_prices.sort_values('Date')
    
    # Add some useful time-based features
    df_prices['Year'] = df_prices['Date'].dt.year
    df_prices['Month'] = df_prices['Date'].dt.month
    df_prices['Day'] = df_prices['Date'].dt.day
    
    # Calculate daily returns and volatility
    df_prices['Daily_Return'] = df_prices['Price'].pct_change()
    df_prices['Volatility'] = df_prices['Daily_Return'].rolling(window=30).std() * np.sqrt(252)  # Annualized
    
    # Load the events data
    events_path = os.path.join(script_dir, '..', 'data', 'raw', 'oil_events_sample.csv')
    df_events = pd.read_csv(events_path, parse_dates=['event_date'])
    
    return df_prices, df_events

def plot_price_trend(df_prices, df_events):
    """Plot the oil price trend with major events."""
    plt.figure(figsize=(16, 8))
    
    # Plot price
    plt.plot(df_prices['Date'], df_prices['Price'], 'b-', label='Brent Crude Price', alpha=0.7)
    
    # Add events to the plot
    for _, event in df_events.iterrows():
        plt.axvline(x=event['event_date'], color='r', linestyle='--', alpha=0.7)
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
    
    # Save the plot
    output_path = os.path.join(REPORTS_FIGURES_DIR, 'price_with_events.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Price trend with events saved to '{output_path}'")
    plt.close()

def detect_change_points(df_prices):
    """Detect change points in the time series."""
    print("\nRunning change point detection...")
    
    # Prepare data for ruptures
    signal = df_prices[['Price']].values
    
    # Initialize and fit the model
    algo = rpt.Pelt(model="rbf", min_size=30).fit(signal)
    
    # Detect change points (using a penalty parameter)
    result = algo.predict(pen=3)
    
    return result

def plot_change_points(df_prices, change_points, df_events):
    """Plot the time series with detected change points."""
    plt.figure(figsize=(16, 8))
    
    # Plot price
    plt.plot(df_prices['Date'], df_prices['Price'], 'b-', label='Price', alpha=0.7)
    
    # Add change points to the plot
    for i, cp in enumerate(change_points[:-1]):  # The last one is the end of the series
        if i == 0:
            plt.axvline(x=df_prices['Date'].iloc[cp], color='g', linestyle='-', 
                       alpha=0.7, label='Change Point')
        else:
            plt.axvline(x=df_prices['Date'].iloc[cp], color='g', linestyle='-', alpha=0.7)
    
    # Add events
    for _, event in df_events.iterrows():
        plt.axvline(x=event['event_date'], color='r', linestyle='--', alpha=0.5)
    
    plt.title('Brent Crude Oil Prices with Change Points and Events', fontsize=16)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Price (USD)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.tight_layout()
    
    # Save the plot
    output_path = os.path.join(REPORTS_FIGURES_DIR, 'change_points_analysis.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Change point analysis saved to '{output_path}'")
    plt.close()

def analyze_seasonality(df_prices):
    """Analyze and plot seasonal patterns."""
    # Monthly average prices
    monthly_avg = df_prices.groupby('Month')['Price'].mean()
    
    plt.figure(figsize=(12, 6))
    monthly_avg.plot(kind='bar', color='skyblue')
    plt.title('Average Monthly Oil Prices', fontsize=16)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Average Price (USD)', fontsize=12)
    plt.xticks(rotation=0)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    output_path = os.path.join(REPORTS_FIGURES_DIR, 'monthly_average_prices.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Monthly average prices saved to '{output_path}'")
    plt.close()

def generate_summary_statistics(df_prices):
    """Generate and display summary statistics."""
    print("\nSummary Statistics:")
    print("-" * 50)
    print(f"Time period: {df_prices['Date'].min().strftime('%Y-%m-%d')} to {df_prices['Date'].max().strftime('%Y-%m-%d')}")
    print(f"Total trading days: {len(df_prices)}")
    print("\nPrice Statistics:")
    print(df_prices['Price'].describe().to_string())
    
    # Annualized volatility
    annual_volatility = df_prices['Daily_Return'].std() * np.sqrt(252)
    print(f"\nAnnualized Volatility: {annual_volatility:.2%}")
    
    # Save statistics to a text file
    stats_path = os.path.join(BASE_DIR, 'reports', 'summary_statistics.txt')
    with open(stats_path, 'w') as f:
        f.write("Brent Crude Oil Price Analysis\n")
        f.write("="*50 + "\n\n")
        f.write(f"Time period: {df_prices['Date'].min().strftime('%Y-%m-%d')} to {df_prices['Date'].max().strftime('%Y-%m-%d')}\n")
        f.write(f"Total trading days: {len(df_prices)}\n\n")
        f.write("Price Statistics:\n")
        f.write(df_prices['Price'].describe().to_string())
        f.write(f"\n\nAnnualized Volatility: {annual_volatility:.2%}\n")

# Main execution
if __name__ == "__main__":
    try:
        # Load and prepare data
        df_prices, df_events = load_and_prepare_data()
        
        # Generate plots and analysis
        plot_price_trend(df_prices, df_events)
        
        # Change point detection
        change_points = detect_change_points(df_prices)
        plot_change_points(df_prices, change_points, df_events)
        
        # Seasonal analysis
        analyze_seasonality(df_prices)
        
        # Generate summary statistics
        generate_summary_statistics(df_prices)
        
        # Save processed data
        prices_output = os.path.join(DATA_PROCESSED_DIR, 'processed_prices.csv')
        events_output = os.path.join(DATA_PROCESSED_DIR, 'processed_events.csv')
        
        df_prices.to_csv(prices_output, index=False)
        df_events.to_csv(events_output, index=False)
        print(f"\nProcessed data saved to '{DATA_PROCESSED_DIR}'")
        
    except Exception as e:
        print(f"\nAn error occurred: {str(e)}")
        raise
