import React, { useState, useEffect } from 'react';
import { Calendar, dateFnsLocalizer } from 'react-big-calendar';
import format from 'date-fns/format';
import parse from 'date-fns/parse';
import startOfWeek from 'date-fns/startOfWeek';
import getDay from 'date-fns/getDay';
import 'react-big-calendar/lib/css/react-big-calendar.css';
import './EconomicCalendar.css';

const locales = {
  'en-US': require('date-fns/locale/en-US'),
};

const localizer = dateFnsLocalizer({
  format,
  parse,
  startOfWeek,
  getDay,
  locales,
});

const EconomicCalendar = () => {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // TODO: Replace with actual API call
    const fetchEconomicEvents = async () => {
      try {
        // Simulating API call with mock data
        const mockEvents = [
          {
            id: 1,
            title: 'USD: FOMC Statement',
            start: new Date(2023, 10, 15, 14, 0), // Nov 15, 2023, 2:00 PM
            end: new Date(2023, 10, 15, 15, 0),  // Nov 15, 2023, 3:00 PM
            impact: 'high',
            currency: 'USD',
          },
          {
            id: 2,
            title: 'EUR: GDP q/q',
            start: new Date(2023, 10, 16, 10, 0),
            end: new Date(2023, 10, 16, 11, 0),
            impact: 'medium',
            currency: 'EUR',
          },
          {
            id: 3,
            title: 'GBP: CPI y/y',
            start: new Date(2023, 10, 17, 9, 30),
            end: new Date(2023, 10, 17, 10, 30),
            impact: 'high',
            currency: 'GBP',
          },
        ];
        
        setEvents(mockEvents);
        setLoading(false);
      } catch (err) {
        setError('Failed to fetch economic events');
        setLoading(false);
        console.error('Error fetching economic events:', err);
      }
    };

    fetchEconomicEvents();
  }, []);

  const eventStyleGetter = (event) => {
    let backgroundColor = '';
    
    switch (event.impact) {
      case 'high':
        backgroundColor = '#e74c3c';
        break;
      case 'medium':
        backgroundColor = '#f39c12';
        break;
      default:
        backgroundColor = '#3498db';
    }

    const style = {
      backgroundColor,
      borderRadius: '4px',
      opacity: 0.9,
      color: 'white',
      border: '0px',
      display: 'block',
      padding: '2px 5px',
    };

    return {
      style,
    };
  };

  if (loading) {
    return <div className="loading">Loading economic events...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  return (
    <div className="economic-calendar">
      <Calendar
        localizer={localizer}
        events={events}
        startAccessor="start"
        endAccessor="end"
        style={{ height: 600 }}
        eventPropGetter={eventStyleGetter}
        views={['month', 'week', 'day', 'agenda']}
        defaultView="week"
        popup
        selectable
      />
    </div>
  );
};

export default EconomicCalendar;
