# Task 1: Analysis Workflow and Methodology

## 1. Data Analysis Workflow

### 1.1 Data Collection
- **Brent Crude Oil Prices**: Daily closing prices from 1987-2022
- **Event Data**: Major geopolitical, economic, and OPEC-related events

### 1.2 Data Preprocessing
1. **Data Cleaning**
   - Handle missing values
   - Standardize date formats
   - Remove duplicates

2. **Feature Engineering**
   - Calculate daily returns
   - Compute rolling volatility (30-day)
   - Add time-based features (year, month, day)
   - Categorize events by type and impact

3. **Exploratory Data Analysis (EDA)**
   - Price trends over time
   - Volatility clustering identification
   - Event impact analysis

### 1.3 Model Implementation
1. **Change Point Detection**
   - Use PELT algorithm from `ruptures`
   - Optimize penalty parameter
   - Identify structural breaks

2. **Event Analysis**
   - Correlate change points with events
   - Measure price impact
   - Statistical significance testing

## 2. Event Data

### 2.1 Event Categories
1. **Geopolitical Events**
   - Wars and conflicts
   - Sanctions
   - Political instability

2. **Economic Events**
   - Financial crises
   - Recessions
   - Market crashes

3. **OPEC/Supply Decisions**
   - Production cuts/increases
   - Quota changes
   - Policy shifts

### 2.2 Data Structure
- `event_date`: Date of occurrence
- `event_type`: Category (Geopolitical, Economic, OPEC, etc.)
- `event_description`: Brief description
- `impact_region`: Geographic scope
- `severity`: Qualitative impact (Low to Very High)
- `price_impact`: Quantitative price change (%)

## 3. Assumptions and Limitations

### 3.1 Key Assumptions
1. **Market Efficiency**
   - Prices reflect all available information
   - Immediate impact of events on prices

2. **Data Quality**
   - Historical prices are accurate
   - Event dates are correctly recorded

3. **Model Assumptions**
   - Linear relationships between events and prices
   - Stationarity within identified segments

### 3.2 Limitations
1. **Correlation vs. Causation**
   - Identified relationships are statistical, not necessarily causal
   - Multiple factors may influence price movements

2. **Data Limitations**
   - Limited to publicly available data
   - Potential reporting biases in event data

3. **Model Limitations**
   - Assumes constant parameters between change points
   - May miss subtle or gradual changes

## 4. Communication Strategy

### 4.1 Target Audiences
1. **Executive Summary**
   - High-level insights
   - Key findings
   - Actionable recommendations

2. **Technical Report**
   - Detailed methodology
   - Statistical analysis
   - Model specifications

3. **Interactive Dashboard**
   - Visual exploration
   - Filterable by time period/event type
   - Downloadable reports

## 5. Time Series Analysis

### 5.1 Key Properties
1. **Trend Analysis**
   - Long-term price movements
   - Cyclical patterns

2. **Stationarity**
   - Augmented Dickey-Fuller test
   - Differencing if non-stationary

3. **Volatility Clustering**
   - ARCH/GARCH effects
   - Risk assessment

## 6. Change Point Analysis

### 6.1 Purpose
- Identify structural breaks in price series
- Detect regime changes
- Understand market dynamics

### 6.2 Implementation
- **Algorithm**: Pruned Exact Linear Time (PELT)
- **Parameters**:
  - Cost function: Least squares
  - Minimum segment length: 30 days
  - Penalty: 3*log(n)

### 6.3 Expected Outputs
1. **Change Points**
   - Dates of structural breaks
   - Confidence intervals

2. **Segment Analysis**
   - Mean/variance per segment
   - Duration between changes

3. **Event Correlation**
   - Proximity to known events
   - Impact assessment

## 7. Next Steps
1. Implement advanced time series models
2. Add more sophisticated event analysis
3. Develop interactive visualizations
4. Create automated reporting

---
*Last Updated: August 20, 2025*
