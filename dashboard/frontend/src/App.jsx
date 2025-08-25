import React, { useState } from 'react';
import PriceChart from './components/PriceChart';
import VolatilityChart from './components/VolatilityChart';
import ImpactAnalysis from './components/ImpactAnalysis';
import { format, subMonths } from 'date-fns';

function App() {
  const [dateRange, setDateRange] = useState({
    start: '2020-01-01',
    end: '2023-12-31'
  });

  const styles = {
    app: {
      minHeight: '100vh',
      backgroundColor: '#f9fafb',
      padding: '1rem',
      fontFamily: 'Arial, sans-serif'
    },
    container: {
      maxWidth: '1280px',
      margin: '0 auto'
    },
    header: {
      fontSize: '1.875rem',
      fontWeight: 'bold',
      color: '#1f2937',
      marginBottom: '1.5rem'
    },
    card: {
      backgroundColor: 'white',
      padding: '1rem',
      borderRadius: '0.5rem',
      boxShadow: '0 1px 3px rgba(0,0,0,0.1)',
      marginBottom: '1.5rem'
    },
    cardTitle: {
      fontSize: '1.25rem',
      fontWeight: 600,
      color: '#111827',
      marginBottom: '1rem',
      paddingBottom: '0.5rem',
      borderBottom: '1px solid #e5e7eb'
    },
    sectionTitle: {
      fontSize: '1.25rem',
      fontWeight: 600,
      color: '#4b5563',
      marginBottom: '1rem'
    },
    dateRangeContainer: {
      display: 'flex',
      flexWrap: 'wrap',
      gap: '1rem',
      marginBottom: '1rem'
    },
    dateInput: {
      border: '1px solid #d1d5db',
      borderRadius: '0.375rem',
      padding: '0.5rem 0.75rem',
      fontSize: '0.875rem'
    },
    dateLabel: {
      display: 'block',
      fontSize: '0.875rem',
      fontWeight: 500,
      color: '#374151',
      marginBottom: '0.25rem'
    },
    chartsGrid: {
      display: 'grid',
      gridTemplateColumns: '1fr',
      gap: '1.5rem',
      marginBottom: '1.5rem'
    },
    '@media (min-width: 768px)': {
      chartsGrid: {
        gridTemplateColumns: '1fr 1fr'
      }
    }
  };

  return (
    <div style={styles.app}>
      <div style={styles.container}>
        <h1 style={styles.header}>Brent Oil Price Analysis</h1>
        
        <div style={styles.card}>
          <h2 style={styles.cardTitle}>Date Range</h2>
          <div style={styles.dateRangeContainer}>
            <div>
              <label style={styles.dateLabel}>Start Date</label>
              <input
                type="date"
                value={dateRange.start}
                onChange={(e) => setDateRange({...dateRange, start: e.target.value})}
                style={styles.dateInput}
              />
            </div>
            <div>
              <label style={styles.dateLabel}>End Date</label>
              <input
                type="date"
                value={dateRange.end}
                onChange={(e) => setDateRange({...dateRange, end: e.target.value})}
                style={styles.dateInput}
              />
            </div>
          </div>
        </div>

        <div style={styles.card}>
          <h2 style={styles.cardTitle}>Price Chart</h2>
          <PriceChart dateRange={dateRange} />
        </div>

        <div style={styles.chartsGrid}>
          <div style={styles.card}>
            <h2 style={styles.cardTitle}>Volatility Analysis</h2>
            <h2 style={styles.sectionTitle}>Market Volatility</h2>
            <VolatilityChart dateRange={dateRange} />
          </div>

          <div style={styles.card}>
            <h2 style={styles.sectionTitle}>Event Impact Analysis</h2>
            <ImpactAnalysis dateRange={dateRange} />
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
