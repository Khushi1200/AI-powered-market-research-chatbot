import React, { useEffect, useState } from 'react';
import client from '../api';

export default function Sidebar({ view, setView, activeConversationId, onSelectConversation, onNewChat }) {
  const [conversations, setConversations] = useState([]);

  useEffect(() => {
    if (view === 'chat') {
      loadConversations();
    }
  }, [view, activeConversationId]);

  const loadConversations = async () => {
    try {
      const res = await client.get('/conversations/');
      setConversations(res.data);
    } catch (err) {
      console.error('Failed to load conversations', err);
    }
  };

  return (
    <div className="sidebar">
      <h2>Market Research AI</h2>

      <div
        className={`nav-link ${view === 'chat' ? 'active' : ''}`}
        onClick={() => setView('chat')}
      >
        💬 Chat
      </div>
      <div
        className={`nav-link ${view === 'dashboard' ? 'active' : ''}`}
        onClick={() => setView('dashboard')}
      >
        📊 Analytics Dashboard
      </div>

      {view === 'chat' && (
        <>
          <div
            className="nav-link"
            style={{ marginTop: 20, background: '#4F46E5' }}
            onClick={onNewChat}
          >
            + New Chat
          </div>

          <div style={{ marginTop: 20, overflowY: 'auto', flex: 1 }}>
            <p style={{ fontSize: 12, color: '#8888aa', marginBottom: 8 }}>RECENT CONVERSATIONS</p>
            {conversations.map((c) => (
              <div
                key={c.id}
                className={`conversation-item ${activeConversationId === c.id ? 'active' : ''}`}
                onClick={() => onSelectConversation(c.id)}
              >
                {c.title}
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
}
