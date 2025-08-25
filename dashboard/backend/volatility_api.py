from flask import Blueprint, jsonify, request
import pandas as pd
import numpy as np
import os

volatility_api = Blueprint('volatility_api', __name__)

def calculate_volatility(prices, window=30):
    """Calculate rolling volatility (standard deviation of returns)."""
    # Make a copy to avoid modifying the original dataframe
    df = prices[['Date', 'Price']].copy()
    df = df.set_index('Date')
    
    # Calculate log returns
    returns = np.log(df['Price']).diff()
    
    # Calculate rolling volatility (annualized)
    volatility = returns.rolling(window=window).std() * np.sqrt(252)
    
    # Reset index to get dates back as a column
    result = volatility.reset_index()
    result.columns = ['date', 'volatility']
    
    # Drop NaN values
    return result.dropna()

@volatility_api.route('/volatility')
def get_volatility():
    try:
        window = int(request.args.get('window', 30))  # Default 30-day window
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        # Get price data
        prices_file = os.path.join(os.path.dirname(__file__), '../../data/processed/brent_prices_processed.csv')
        df_prices = pd.read_csv(prices_file, parse_dates=['Date'], dayfirst=True)
        
        # Filter by date range if provided
        if start_date:
            start_date = pd.to_datetime(start_date)
            df_prices = df_prices[df_prices['Date'] >= start_date]
            
        if end_date:
            end_date = pd.to_datetime(end_date)
            df_prices = df_prices[df_prices['Date'] <= end_date]
        
        if df_prices.empty:
            return jsonify([])
        
        # Calculate volatility
        volatility = calculate_volatility(df_prices, window)
        
        # Convert to list of dicts for JSON response
        result = volatility.to_dict('records')
        
        return jsonify(result)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e), 'type': type(e).__name__}), 500

@volatility_api.route('/impact-analysis')
def get_impact_analysis():
    try:
        # Get price and event data
        prices_file = os.path.join(os.path.dirname(__file__), '../../data/processed/brent_prices_processed.csv')
        events_file = os.path.join(os.path.dirname(__file__), '../../data/raw/oil_events_sample.csv')
        
        df_prices = pd.read_csv(prices_file, parse_dates=['Date'], dayfirst=True).set_index('Date')
        df_events = pd.read_csv(events_file, parse_dates=['event_date'], dayfirst=True)
        
        # Calculate daily returns
        df_prices['returns'] = np.log(df_prices['Price']).diff()
        
        # For each event, get returns in a window around the event
        window_days = 10  # 5 days before and after
        impact_data = []
        
        for _, event in df_events.iterrows():
            event_date = event['event_date']
            if event_date in df_prices.index:
                start_idx = max(0, df_prices.index.get_loc(event_date) - window_days)
                end_idx = min(len(df_prices), df_prices.index.get_loc(event_date) + window_days + 1)
                
                window_data = df_prices.iloc[start_idx:end_idx].copy()
                window_data['days_from_event'] = (window_data.index - event_date).days
                window_data['event_type'] = event['event_type']
                window_data['event_description'] = event['event_description']
                window_data['event_date'] = event_date.strftime('%Y-%m-%d')
                
                impact_data.append(window_data.reset_index())
        
        if not impact_data:
            return jsonify({'message': 'No events found in the price data'}), 404
            
        # Combine all event windows
        df_impact = pd.concat(impact_data)
        
        # Convert to list of dicts for JSON response
        result = df_impact[['Date', 'days_from_event', 'returns', 'event_type', 'event_description', 'event_date']]\
            .rename(columns={'Date': 'date', 'returns': 'return'})\
            .to_dict('records')
            
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
