# Brent Oil Price Analysis

> Advanced analytics platform for monitoring and forecasting Brent crude oil prices with Bayesian change point detection

## 🎯 Overview

A comprehensive toolkit for analyzing Brent crude oil prices, featuring Bayesian change point detection, interactive visualization, and event impact analysis.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+ (for dashboard)

### Installation
```bash
git clone https://github.com/milki93/oil_price_analysis.git
cd oil_price_analysis
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cd dashboard/frontend && npm install
```

### Running the Application
```bash
# Terminal 1 - Start backend
cd dashboard/backend
python app.py

# Terminal 2 - Start frontend
cd dashboard/frontend
npm run dev
```
Access the dashboard at: http://localhost:3000

## Core Functionality

### 1. Bayesian Change Point Detection
- Identifies structural breaks using PELT and Binary Segmentation
- Provides confidence scores and uncertainty estimates

### 2. Price Analysis
- Historical price tracking (daily/weekly/monthly)
- Key metrics: returns, moving averages, volatility, market correlations

### 3. Volatility Modeling
- GARCH family models for forecasting
- Risk assessment with VaR calculations

### 4. Event Impact Analysis
- Correlates price movements with geopolitical events
- Quantifies impact and identifies patterns

## Technical Implementation

### Backend (Flask)
- **Endpoints**:
  - `GET /api/prices` - Historical data
  - `GET /api/volatility` - Volatility metrics
  - `GET /api/events` - Geopolitical events
  - `GET /api/change-points` - Detected change points

- **Features**:
  - Data validation and cleaning
  - Time series processing
  - Redis caching
  - Background tasks

### Frontend (React)
- **Components**:
  - Interactive price charts
  - Volatility visualization
  - Event impact timeline
  - Responsive UI with theme support

## Project Structure
```
oil_price_analysis/
├── dashboard/         # Web app (Flask + React)
├── data/              # Raw and processed data
├── docs/             # Documentation
├── src/              # Core Python package
└── scripts/          # Utility scripts
```

