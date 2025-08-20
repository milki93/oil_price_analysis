# Brent Oil Price Analysis

A comprehensive Python package for analyzing Brent crude oil prices and their relationship with major geopolitical and economic events.

## Features

- **Data Loading**: Easy loading of oil price and event data
- **Time Series Analysis**: Stationarity testing, change point detection
- **Visualization**: Interactive plots for price trends, volatility, and returns
- **Event Analysis**: Correlation between major events and price movements

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/oil-price-analysis.git
   cd oil-price-analysis
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the package in development mode:
   ```bash
   pip install -e .
   ```

## Usage

### Command Line

```bash
# Run the main analysis
python src/run_analysis.py
```

### Python API

```python
from oil_analysis import load_data, preprocess_data, plot_price_timeline

# Load and prepare data
df_prices, df_events = load_data()
df_prices = preprocess_data(df_prices)

# Generate visualizations
plot_price_timeline(df_prices, df_events)
```

## Project Structure

```
oil_price_analysis/
├── data/
│   ├── raw/               # Raw data files
│   └── processed/         # Processed data
├── docs/                  # Documentation
├── notebooks/             # Jupyter notebooks for exploration
├── reports/               # Generated reports and figures
├── src/
│   └── oil_analysis/      # Main package
│       ├── __init__.py
│       ├── analysis.py    # Analysis functions
│       ├── data_loader.py # Data loading utilities
│       └── visualization.py # Plotting functions
├── tests/                 # Unit tests
├── .gitignore
├── README.md
├── requirements.txt
└── setup.py
```

## Data Sources

- **Oil Prices**: [Brent Crude Prices](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=pet&s=rbrte&f=d)
- **Events Data**: Manually curated dataset of major events

## License

MIT
```

## Setup Instructions
1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Data Sources
- Brent crude oil price data (to be collected)
- Geopolitical event timeline (to be compiled)

## Getting Started
1. Run the data collection notebook in `notebooks/`
2. Execute the analysis pipeline from `src/`
3. View results in `reports/`
