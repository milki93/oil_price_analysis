import React, { useState, useEffect } from 'react';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ReferenceLine, ResponsiveContainer
} from 'recharts';
import { API_ENDPOINTS } from '../config';

const PriceChart = ({ dateRange }) => {
  const [priceData, setPriceData] = useState([]);
  const [events, setEvents] = useState([]);
  const [changePoints, setChangePoints] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      setLoading(true);
      try {
        const startParam = dateRange.start ? `start_date=${dateRange.start}` : '';
        const endParam = dateRange.end ? `&end_date=${dateRange.end}` : '';

        // Fetch price data
        const priceUrl = new URL(API_ENDPOINTS.PRICES);
        if (dateRange.start) priceUrl.searchParams.append('start_date', dateRange.start);
        if (dateRange.end) priceUrl.searchParams.append('end_date', dateRange.end);
        const priceRes = await fetch(priceUrl);
        if (!priceRes.ok) throw new Error('Failed to fetch price data');
        const priceJson = await priceRes.json();

        // Fetch events data
        const eventsUrl = new URL(API_ENDPOINTS.EVENTS);
        if (dateRange.start) eventsUrl.searchParams.append('start_date', dateRange.start);
        if (dateRange.end) eventsUrl.searchParams.append('end_date', dateRange.end);
        const eventsRes = await fetch(eventsUrl);
        if (!eventsRes.ok) throw new Error('Failed to fetch events data');
        const eventsJson = await eventsRes.json();

        // Fetch change points data
        const cpUrl = new URL(API_ENDPOINTS.CHANGE_POINTS);
        if (dateRange.start) cpUrl.searchParams.append('start_date', dateRange.start);
        if (dateRange.end) cpUrl.searchParams.append('end_date', dateRange.end);
        const cpRes = await fetch(cpUrl);
        if (!cpRes.ok) throw new Error('Failed to fetch change points data');
        const cpJson = await cpRes.json();

        setPriceData(priceJson);
        setEvents(eventsJson);
        setChangePoints(cpJson);
        setError(null);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [dateRange]);

  const styles = {
    loading: {
      padding: '1rem',
      textAlign: 'center'
    },
    error: {
      color: '#ef4444',
      padding: '1rem'
    }
  };

  if (loading) return <div style={styles.loading}>Loading price data...</div>;
  if (error) return <div style={styles.error}>Error: {error}</div>;

  return (
    <ResponsiveContainer width="100%" height={400}>
      <LineChart data={priceData} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="Date" />
        <YAxis domain={["auto", "auto"]} />
        <Tooltip />
        <Legend />
        <Line type="monotone" dataKey="Price" stroke="#8884d8" dot={false} />

        {events.map((event, idx) => (
          <ReferenceLine
            key={`event-${idx}`}
            x={event.event_date}
            stroke="red"
            strokeDasharray="3 3"
            label={{ value: event.event_type, position: 'top', fill: 'red', fontSize: 10 }}
          />
        ))}

        {changePoints.map((cp, idx) => (
          <ReferenceLine
            key={`cp-${idx}`}
            x={cp.date}
            stroke="green"
            strokeDasharray="5 5"
            label={{ value: 'Change Point', position: 'bottom', fill: 'green', fontSize: 10 }}
          />
        ))}
      </LineChart>
    </ResponsiveContainer>
  );
};

export default PriceChart;
