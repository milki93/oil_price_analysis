from flask import Blueprint, jsonify, request
import pandas as pd
import os
from datetime import datetime

events_api = Blueprint('events_api', __name__)

@events_api.route('/events')
def get_events():
    try:
        # Get date range parameters
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        # Get the absolute path to the events file
        events_file = os.path.join(os.path.dirname(__file__), '../../data/raw/oil_events_sample.csv')
        
        # Read the CSV file
        df = pd.read_csv(events_file, parse_dates=['event_date'], dayfirst=True)
        
        # Filter by date range if provided
        if start_date:
            start_date = pd.to_datetime(start_date)
            df = df[df['event_date'] >= start_date]
            
        if end_date:
            end_date = pd.to_datetime(end_date)
            df = df[df['event_date'] <= end_date]
        
        # Sort by date
        df = df.sort_values('event_date', ascending=False)
        
        # Convert to list of dictionaries
        events = []
        for _, row in df.iterrows():
            event = {
                'event_date': row['event_date'].strftime('%Y-%m-%d'),
                'event_type': row['event_type'],
                'event_description': row['event_description'],
                'impact_region': row.get('impact_region', ''),
                'severity': row.get('severity', '')
            }
            events.append(event)
            
        return jsonify(events)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
