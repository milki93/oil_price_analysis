#!/bin/bash

# Activate virtual environment
source venv/bin/activate

# Install/update requirements
echo "Installing/updating required packages..."
pip install --upgrade pip
pip install -r requirements.txt

# Create necessary directories
mkdir -p reports/figures

# Run the analysis
echo -e "\nRunning analysis..."
python src/initial_analysis.py

echo -e "\nAnalysis complete! Check the 'reports/figures' directory for output."
