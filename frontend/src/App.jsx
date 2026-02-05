import React, { useState, useEffect } from 'react';

function App() {
  const [reviews, setReviews] = useState([]);

  useEffect(() => {
    // Example WebSocket integration
    const ws = new WebSocket('ws://localhost:8000/ws/review');
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setReviews(prev => [...prev, data]);
    };
    return () => ws.close();
  }, []);

  return (
    <div style={{ padding: '20px', fontFamily: 'Inter, sans-serif' }}>
      <h1>NEURALEDGE</h1>
      <p>Real-Time AI Code Review & Pair Programming Platform</p>
      <div>
        {reviews.map((rev, i) => (
          <div key={i} style={{ border: '1px solid #ddd', padding: '10px', margin: '10px 0' }}>
            <strong>{rev.type}</strong>: {rev.message}
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;