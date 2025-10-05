import React, { useState, useEffect } from 'react';
import { webSocketService } from '../../services/websocket';
import './BotAnalysis.css';

const BotAnalysis = () => {
  const [messages, setMessages] = useState([]);

  useEffect(() => {
    // Connect to WebSocket when component mounts
    webSocketService.connect();

    // Add message handler
    const removeHandler = webSocketService.addMessageHandler((message) => {
      setMessages(prev => [...prev, message].slice(-100)); // Keep last 100 messages
    });

    // Cleanup on unmount
    return () => {
      removeHandler();
      webSocketService.disconnect();
    };
  }, []);

  return (
    <div className="bot-analysis">
      <h2>Bot Analysis</h2>
      <div className="analysis-console">
        {messages.map((msg, index) => (
          <div key={index} className="message">{msg}</div>
        ))}
      </div>
    </div>
  );
};

export default BotAnalysis;
