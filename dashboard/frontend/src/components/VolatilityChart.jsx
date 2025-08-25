import React, { useState, useEffect } from 'react';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';
import { API_ENDPOINTS } from '../config';

const VolatilityChart = ({ dateRange }) => {
  const [volatilityData, setVolatilityData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [windowSize, setWindowSize] = useState(30);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchVolatility = async () => {
      setLoading(true);
      try {
        const url = new URL(API_ENDPOINTS.VOLATILITY);
        url.searchParams.append('window', windowSize);
        if (dateRange?.start) url.searchParams.append('start_date', dateRange.start);
        if (dateRange?.end) url.searchParams.append('end_date', dateRange.end);
        
        const response = await fetch(url);
        if (!response.ok) {
          throw new Error('Failed to fetch volatility data');
        }
        const data = await response.json();
        setVolatilityData(data);
        setError(null);
      } catch (err) {
        setError('Failed to load volatility data. ' + err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchVolatility();
  }, [windowSize, dateRange]);

  const styles = {
    container: {
      marginTop: '2rem'
    },
    header: {
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      marginBottom: '1rem'
    },
    title: {
      fontSize: '1.125rem',
      fontWeight: 600
    },
    controls: {
      display: 'flex',
      alignItems: 'center',
      gap: '0.5rem'
    },
    label: {
      fontSize: '0.875rem'
    },
    select: {
      border: '1px solid #d1d5db',
      borderRadius: '0.375rem',
      padding: '0.25rem 0.5rem',
      fontSize: '0.875rem'
    },
    loading: {
      padding: '1rem',
      textAlign: 'center'
    },
    error: {
      color: '#ef4444',
      padding: '1rem'
    }
  };

  if (loading) return <div style={styles.loading}>Loading volatility data...</div>;
  if (error) return <div style={styles.error}>{error}</div>;

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <h3 style={styles.title}>Price Volatility</h3>
        <div style={styles.controls}>
          <label htmlFor="windowSize" style={styles.label}>Window Size (days):</label>
          <select
            id="windowSize"
            value={windowSize}
            onChange={(e) => setWindowSize(Number(e.target.value))}
            style={styles.select}
          >
            <option value={10}>10</option>
            <option value={30}>30</option>
            <option value={60}>60</option>
            <option value={90}>90</option>
          </select>
        </div>
      </div>

      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={volatilityData} margin={{ top: 10, right: 30, left: 0, bottom: 0 }}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="date" />
          <YAxis domain={["auto", "auto"]} />
          <Tooltip />
          <Legend />
          <Line type="monotone" dataKey="volatility" stroke="#82ca9d" dot={false} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default VolatilityChart;
