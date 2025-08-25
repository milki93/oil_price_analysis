import pandas as pd
import os

# Define file paths
raw_data_path = os.path.join(os.path.dirname(__file__), '../data/raw/BrentOilPrices.csv')
processed_dir = os.path.join(os.path.dirname(__file__), '../data/processed')
processed_file = os.path.join(processed_dir, 'brent_prices_processed.csv')

# Create processed directory if it doesn't exist
os.makedirs(processed_dir, exist_ok=True)

# Read the raw data
print(f"Reading data from {raw_data_path}...")
df = pd.read_csv(raw_data_path, parse_dates=['Date'], dayfirst=True)

# Ensure the data is sorted by date
df = df.sort_values('Date')

# Save the processed data
print(f"Saving processed data to {processed_file}...")
df.to_csv(processed_file, index=False)

print("Data processing complete!")
