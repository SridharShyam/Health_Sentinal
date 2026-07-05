import React, { useState, useRef, useEffect } from 'react';
import { api } from '../services/api';

const AIChat = ({ patientContext }) => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([
    { role: 'ai', text: "Hello! I'm your Health Co-Pilot. I can help explain your risk assessment or diet plan. Ask me anything!" }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isOpen]);

  const toggleChat = () => setIsOpen(!isOpen);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = input.trim();
    setInput('');
    setMessages(prev => [...prev, { role: 'user', text: userMessage }]);
    setIsLoading(true);

    try {
        // If patientContext is empty/null, we pass a default message
        const context = patientContext || { note: "No patient profile has been generated yet." };
        const data = await api.chatWithAI(userMessage, context);
        setMessages(prev => [...prev, { role: 'ai', text: data.response }]);
    } catch (error) {
        setMessages(prev => [...prev, { role: 'ai', text: "Sorry, I'm having trouble connecting to the server right now." }]);
    } finally {
        setIsLoading(false);
    }
  };

  return (
    <>
      {/* Floating Action Button */}
      <button 
        className="chat-fab" 
        onClick={toggleChat}
        title="Chat with AI Co-Pilot"
      >
        💬
      </button>

      {/* Chat Panel */}
      <div className={`chat-panel glass-panel ${isOpen ? 'open' : ''}`}>
        <div className="chat-header">
            <h3>🧠 Health Co-Pilot</h3>
            <button className="chat-close-btn" onClick={toggleChat}>&times;</button>
        </div>
        
        <div className="chat-messages">
            {messages.map((msg, idx) => (
                <div key={idx} className={`chat-message ${msg.role}`}>
                    <div className="message-bubble">
                        {msg.text}
                    </div>
                </div>
            ))}
            {isLoading && (
                <div className="chat-message ai">
                    <div className="message-bubble typing-indicator">
                        <span>.</span><span>.</span><span>.</span>
                    </div>
                </div>
            )}
            <div ref={messagesEndRef} />
        </div>

        <form onSubmit={handleSend} className="chat-input-form">
            <input 
                type="text" 
                value={input}
                onChange={(e) => setInput(e.target.value)}
                placeholder="Ask about your health..."
                disabled={isLoading}
            />
            <button type="submit" disabled={isLoading || !input.trim()} className="btn btn-primary" style={{ padding: '8px 16px' }}>
                Send
            </button>
        </form>
      </div>
    </>
  );
};

export default AIChat;
