class WebSocketService {
  constructor() {
    this.socket = null;
    this.messageHandlers = new Set();
  }

  connect() {
    if (this.socket) {
      return;
    }

    // Use the same host as your API
    const wsProtocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const wsUrl = `${wsProtocol}//${window.location.host}/api/bot/ws/analysis`;
    
    this.socket = new WebSocket(wsUrl);

    this.socket.onopen = () => {
      console.log('WebSocket Connected');
      this.socket.send('start_analysis');
    };

    this.socket.onmessage = (event) => {
      this.messageHandlers.forEach(handler => handler(event.data));
    };

    this.socket.onclose = () => {
      console.log('WebSocket Disconnected');
      this.socket = null;
      // Try to reconnect after 5 seconds
      setTimeout(() => this.connect(), 5000);
    };
  }

  disconnect() {
    if (this.socket) {
      this.socket.close();
      this.socket = null;
    }
  }

  addMessageHandler(handler) {
    this.messageHandlers.add(handler);
    return () => this.messageHandlers.delete(handler);
  }
}

export const webSocketService = new WebSocketService();
