import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import ChatWindow from './components/ChatWindow';
import Dashboard from './components/Dashboard';

export default function App() {
  const [view, setView] = useState('chat'); // 'chat' | 'dashboard'
  const [conversationId, setConversationId] = useState(null);

  const handleNewChat = () => {
    setConversationId(null);
  };

  return (
    <div className="app-layout">
      <Sidebar
        view={view}
        setView={setView}
        activeConversationId={conversationId}
        onSelectConversation={setConversationId}
        onNewChat={handleNewChat}
      />

      <div className="main-content">
        {view === 'chat' ? (
          <ChatWindow conversationId={conversationId} setConversationId={setConversationId} />
        ) : (
          <Dashboard />
        )}
      </div>
    </div>
  );
}
