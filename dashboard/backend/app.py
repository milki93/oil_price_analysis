from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import os

from events_api import events_api
from change_points_api import change_points_api
from volatility_api import volatility_api

app = Flask(__name__)
CORS(app)

# Register blueprints with the /api prefix
app.register_blueprint(events_api, url_prefix='/api')
app.register_blueprint(change_points_api, url_prefix='/api')
app.register_blueprint(volatility_api, url_prefix='/api')

DATA_DIR = os.path.join(os.path.dirname(__file__), '../../data/raw')
PROCESSED_DIR = os.path.join(os.path.dirname(__file__), '../../data/processed')

# Ensure processed directory exists
os.makedirs(PROCESSED_DIR, exist_ok=True)

@app.route('/api/prices')
def get_prices():
    try:
        # Get date range parameters
        start_date_str = request.args.get('start_date')
        end_date_str = request.args.get('end_date')
        
        # Read the processed data file
        processed_file = os.path.join(PROCESSED_DIR, 'brent_prices_processed.csv')
        raw_prices_file = os.path.join(DATA_DIR, 'BrentOilPrices.csv')
        
        # If processed file doesn't exist, create it from raw data
        if not os.path.exists(processed_file) and os.path.exists(raw_prices_file):
            df = pd.read_csv(raw_prices_file, parse_dates=['Date'], dayfirst=True)
            df = df.sort_values('Date')
            df.to_csv(processed_file, index=False)
        elif os.path.exists(processed_file):
            df = pd.read_csv(processed_file, parse_dates=['Date'])
        else:
            return jsonify({'error': 'No price data file found'}), 404
            
        # Filter by date range if provided
        if start_date_str:
            try:
                start_date = pd.to_datetime(start_date_str)
                df = df[df['Date'] >= start_date]
            except Exception as e:
                return jsonify({'error': f'Invalid start_date: {str(e)}'}), 400
            
        if end_date_str:
            try:
                end_date = pd.to_datetime(end_date_str)
                df = df[df['Date'] <= end_date]
            except Exception as e:
                return jsonify({'error': f'Invalid end_date: {str(e)}'}), 400
        
        # Ensure data is sorted by date
        df = df.sort_values('Date')
        
        # Convert to list of dictionaries
        data = []
        for _, row in df.iterrows():
            try:
                price_data = {
                    'Date': row['Date'].strftime('%Y-%m-%d'),
                    'Price': float(row['Price']) if pd.notnull(row['Price']) else None
                }
                
                # Add additional fields if they exist
                optional_fields = ['Open', 'High', 'Low', 'Change %']
                for field in optional_fields:
                    if field in df.columns and pd.notnull(row.get(field)):
                        if field == 'Change %':
                            price_data[field] = float(str(row[field]).rstrip('%'))
                        else:
                            price_data[field] = float(row[field])
                
                data.append(price_data)
            except Exception as e:
                print(f"Error processing row: {e}")
                continue
            
        return jsonify(data)
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e), 'type': type(e).__name__}), 500

@app.route('/')
def index():
    return {'status': 'ok', 'message': 'Oil Price Analysis API'}

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
