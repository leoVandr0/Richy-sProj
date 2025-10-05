import React, { useEffect, useRef, useState, forwardRef } from 'react';
import { ReactTabulator } from 'react-tabulator';
import 'tabulator-tables/dist/css/tabulator.min.css';
import { fetchCurrencyStrength, fetchTradingSignals } from '../../services/api';
import './CurrencyStrengthMeter.css';

const CurrencyStrengthMeter = forwardRef((props, ref) => {
  const [data, setData] = useState([]);
  const [signals, setSignals] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const tableRef = useRef(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        
        // Fetch currency strength data
        const strengthData = await fetchCurrencyStrength();
        const formattedData = strengthData.map(item => ({
          id: item.currency,
          currency: item.currency,
          symbol: getCurrencySymbol(item.currency),
          strength: Math.round(item.strength * 100), // Convert to percentage
          change: item.change || 0,
          trend: item.change >= 0 ? 'up' : 'down'
        }));
        
        setData(formattedData);
        
        // Fetch trading signals
        const signalsData = await fetchTradingSignals();
        setSignals(signalsData);
        
        setLoading(false);
      } catch (err) {
        console.error('Error fetching data:', err);
        setError('Failed to load data. Please try again later.');
        setLoading(false);
      }
    };

    fetchData();
    
    // Set up auto-refresh every 5 minutes
    const intervalId = setInterval(fetchData, 5 * 60 * 1000);
    
    return () => clearInterval(intervalId);
  }, []);

  const getCurrencySymbol = (currency) => {
    const symbols = {
      'USD': 'US Dollar',
      'EUR': 'Euro',
      'GBP': 'British Pound',
      'JPY': 'Japanese Yen',
      'AUD': 'Australian Dollar',
      'CAD': 'Canadian Dollar',
      'CHF': 'Swiss Franc',
      'NZD': 'New Zealand Dollar'
    };
    return symbols[currency] || currency;
  };

  const columns = [
    { 
      title: 'Currency', 
      field: 'currency', 
      width: 100,
      headerSort: false
    },
    { 
      title: 'Symbol', 
      field: 'symbol',
      headerSort: true
    },
    { 
      title: 'Strength', 
      field: 'strength',
      sorter: 'number',
      formatter: (cell) => {
        const value = cell.getValue();
        let color = '';
        
        if (value >= 70) color = '#2ecc71'; // Green
        else if (value >= 50) color = '#f39c12'; // Orange
        else color = '#e74c3c'; // Red
        
        return `<div class="strength-bar">
          <div class="strength-fill" style="width: ${value}%; background-color: ${color};"></div>
          <span class="strength-value">${value}</span>
        </div>`;
      },
      headerSort: true
    },
    { 
      title: 'Change (24h)', 
      field: 'change',
      formatter: (cell) => {
        const value = cell.getValue();
        const isPositive = value >= 0;
        const trendIcon = isPositive ? '▲' : '▼';
        const color = isPositive ? '#2ecc71' : '#e74c3c';
        return `<span style="color: ${color};">${trendIcon} ${Math.abs(value).toFixed(2)}%</span>`;
      },
      headerSort: true
    },
    { 
      title: 'Trend', 
      field: 'trend',
      formatter: (cell) => {
        const value = cell.getValue();
        const isUp = value === 'up';
        const icon = isUp ? '▲' : '▼';
        const color = isUp ? '#2ecc71' : '#e74c3c';
        return `<span style="color: ${color};">${icon}</span>`;
      },
      headerSort: true
    },
  ];

  if (loading) {
    return <div className="loading">Loading currency data...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  return (
    <div className="dashboard-container" ref={ref}>
      <div className="currency-strength-meter">
        <h2>Currency Strength Meter</h2>
        <div className="table-container">
          <ReactTabulator
            ref={tableRef}
            data={data}
            columns={columns}
            layout="fitDataTable"
            responsiveLayout="hide"
            tooltips={true}
            pagination="local"
            paginationSize={10}
            paginationSizeSelector={[10, 20, 50]}
            initialSort={[{ column: 'strength', dir: 'desc' }]}
          />
        </div>
      </div>

      <div className="bot-suggestions">
        <h2>Trading Signals</h2>
        {signals.length > 0 ? (
          <div className="signals-container">
            {signals.map((signal, index) => (
              <div key={index} className={`signal-card ${signal.action.toLowerCase()}`}>
                <div className="signal-header">
                  <span className="symbol">{signal.symbol}</span>
                  <span className={`action ${signal.action.toLowerCase()}`}>
                    {signal.action}
                  </span>
                </div>
                <div className="signal-details">
                  <p>{signal.reason}</p>
                  <div className="signal-meta">
                    <span className="confidence">
                      Confidence: {Math.round(signal.confidence * 100)}%
                    </span>
                    <span className="time">
                      {new Date(signal.timestamp).toLocaleTimeString()}
                    </span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="no-signals">No trading signals available at the moment.</div>
        )}
      </div>
    </div>
  );
});

CurrencyStrengthMeter.displayName = 'CurrencyStrengthMeter';

export default CurrencyStrengthMeter;
