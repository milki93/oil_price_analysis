from flask import Blueprint, jsonify, send_from_directory
import os
import json

change_points_api = Blueprint('change_points_api', __name__)

DATA_DIR = os.path.join(os.path.dirname(__file__), '../../reports/figures/bayesian')
CHANGE_POINTS_FILE = os.path.join(DATA_DIR, 'change_points.json')

@change_points_api.route('/change-points')
def get_change_points():
    try:
        if not os.path.exists(CHANGE_POINTS_FILE):
            return jsonify({'error': 'Change points not found. Run the Bayesian analysis first.'}), 404
            
        with open(CHANGE_POINTS_FILE, 'r') as f:
            change_points = json.load(f)
            
        return jsonify(change_points)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
