import React, { useState, useEffect } from 'react';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';
import { API_ENDPOINTS } from '../config';

const ImpactAnalysis = ({ dateRange }) => {
  const [impactData, setImpactData] = useState([]);
  const [eventTypes, setEventTypes] = useState([]);
  const [selectedEventType, setSelectedEventType] = useState('All');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchImpactData = async () => {
      setLoading(true);
      try {
        const url = new URL(API_ENDPOINTS.IMPACT_ANALYSIS);
        if (dateRange?.start) url.searchParams.append('start_date', dateRange.start);
        if (dateRange?.end) url.searchParams.append('end_date', dateRange.end);

        const response = await fetch(url);
        if (!response.ok) throw new Error('Failed to fetch impact analysis data');
        const data = await response.json();
        setImpactData(data);

        // Extract unique event types
        const types = Array.from(new Set(data.map(d => d.event_type)));
        setEventTypes(['All', ...types]);
        setError(null);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchImpactData();
  }, [dateRange]);

  // Filter data by selected event type
  const filteredData = selectedEventType === 'All'
    ? impactData
    : impactData.filter(d => d.event_type === selectedEventType);

  const styles = {
    container: {
      marginBottom: '1rem'
    },
    filterContainer: {
      marginBottom: '1rem',
      display: 'flex',
      alignItems: 'center',
      gap: '0.5rem'
    },
    label: {
      marginRight: '0.5rem',
      fontWeight: 600
    },
    select: {
      border: '1px solid #d1d5db',
      borderRadius: '0.375rem',
      padding: '0.25rem 0.5rem'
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

  if (loading) return <div style={styles.loading}>Loading impact analysis data...</div>;
  if (error) return <div style={styles.error}>Error: {error}</div>;

  return (
    <div style={styles.container}>
      <div style={styles.filterContainer}>
        <label htmlFor="eventType" style={styles.label}>Filter by Event Type:</label>
        <select
          id="eventType"
          value={selectedEventType}
          onChange={(e) => setSelectedEventType(e.target.value)}
          style={styles.select}
        >
          {eventTypes.map(type => (
            <option key={type} value={type}>{type}</option>
          ))}
        </select>
      </div>

      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={filteredData} margin={{ top: 10, right: 30, left: 0, bottom: 0 }}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="days_from_event" label={{ value: 'Days from Event', position: 'insideBottomRight', offset: -5 }} />
          <YAxis domain={["auto", "auto"]} />
          <Tooltip />
          <Legend />
          <Line type="monotone" dataKey="returns" stroke="#ff7300" dot={false} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default ImpactAnalysis;
