# Brent Oil Price Analysis & Interactive Dashboard

A comprehensive analytical platform for monitoring and analyzing Brent crude oil prices, featuring advanced Bayesian change point detection and an interactive dashboard for exploring price dynamics in relation to geopolitical and economic events.

![Dashboard Screenshot](reports/figures/dashboard_screenshot.png)

## 🌟 Key Features

### Interactive Dashboard
- Real-time visualization of historical Brent oil prices
- Interactive charts with zoom and pan capabilities
- Event impact analysis with customizable date ranges
- Volatility analysis with configurable time windows

### Advanced Analytics
- Bayesian change point detection for identifying structural breaks
- Event correlation analysis
- Statistical modeling of price movements
- Automated report generation

### Data Processing
- Automated data cleaning and preprocessing
- Integration with multiple data sources
- Efficient time series handling
- Data export capabilities

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+ (for the dashboard frontend)
- PostgreSQL (optional, for production deployment)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/milki93/oil_price_analysis.git
   cd oil_price_analysis
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up the dashboard**
   ```bash
   cd dashboard/frontend
   npm install
   ```

## 🖥️ Running the Application

### Start the Backend API
```bash
cd dashboard/backend
python app.py
```

### Start the Frontend Development Server
```bash
cd dashboard/frontend
npm run dev
```

The dashboard will be available at `http://localhost:3000`

## 📊 Data Sources

- **Brent Crude Oil Prices**: [U.S. Energy Information Administration](https://www.eia.gov/)
- **Geopolitical Events**: Manually curated dataset of major global events
- **Economic Indicators**: Various publicly available economic datasets

## 🏗️ Project Structure

```
oil_price_analysis/
├── dashboard/               # Interactive dashboard application
│   ├── backend/            # Flask API server
│   └── frontend/           # React-based frontend
├── data/                   # Data storage
│   ├── raw/                # Raw data files
│   └── processed/          # Processed datasets
├── reports/                # Analysis reports and figures
│   └── figures/            # Generated visualizations
├── scripts/                # Data processing and analysis scripts
├── src/                    # Core Python package
│   └── oil_analysis/       # Analysis modules
├── tests/                  # Test suite
├── .gitignore
├── README.md
└── requirements.txt
```

## 📈 Features in Detail

### Bayesian Change Point Detection
- Implements state-of-the-art Bayesian methods for identifying structural breaks
- Provides uncertainty estimates for detected change points
- Visualizes change points in the context of price movements

### Interactive Visualizations
- Time series plots with event annotations
- Volatility analysis with configurable windows
- Event impact assessment tools
- Custom date range selection

### API Endpoints
- RESTful API for data access
- Support for filtering and aggregation
- CORS enabled for frontend integration

## 🤝 Contributing

Contributions are welcome! Please read our [contributing guidelines](CONTRIBUTING.md) to get started.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📬 Contact

For questions or feedback, please open an issue or contact the maintainers.
```

## Setup Instructions
1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up the dashboard frontend**
   ```bash
   cd dashboard/frontend
   npm install
   ```

## 🚀 Running the Application

### 1. Start the Backend API
```bash
cd dashboard/backend
python app.py
```

### 2. Start the Frontend Development Server
```bash
cd dashboard/frontend
npm run dev
```

The dashboard will be available at `http://localhost:3000`

## 📊 Data Sources

### Primary Data
- **Brent Crude Oil Prices**: [U.S. Energy Information Administration](https://www.eia.gov/)
- **Geopolitical Events**: Curated dataset of major global events affecting oil markets
- **Economic Indicators**: Key economic metrics from various public sources

### Data Processing
- Raw data is processed using scripts in the `scripts/` directory
- Processed data is stored in `data/processed/`
- Event data is mapped to price movements using Bayesian analysis

## 🛠 Project Structure

```
├── dashboard/               # Interactive dashboard application
│   ├── backend/            # Flask API server
│   └── frontend/           # React-based frontend
├── data/                   # Data storage
│   ├── raw/                # Raw data files
│   └── processed/          # Processed datasets
├── reports/                # Analysis reports and figures
│   └── figures/            # Generated visualizations
├── scripts/                # Data processing and analysis scripts
│   ├── process_oil_data.py
│   ├── simple_bayesian.py
│   └── advanced_bayesian_cp.py
└── src/                    # Core Python package
    └── oil_analysis/       # Analysis modules
```

## 📈 Key Features

### Bayesian Change Point Detection
- Implements state-of-the-art Bayesian methods for identifying structural breaks
- Provides uncertainty estimates for detected change points
- Visualizes change points in the context of price movements

### Interactive Dashboard
- Real-time visualization of historical Brent oil prices
- Event impact analysis with customizable date ranges
- Volatility analysis with configurable time windows
- Responsive design for all device types

### API Endpoints
- RESTful API for data access
- Support for filtering and aggregation
- CORS enabled for frontend integration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📬 Contact

For questions or feedback, please open an issue or contact the maintainers.
