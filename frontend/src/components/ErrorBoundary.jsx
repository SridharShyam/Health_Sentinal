import React from 'react';

class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error) {
    // Update state so the next render will show the fallback UI.
    return { hasError: true, error };
  }

  componentDidCatch(error, errorInfo) {
    // You can also log the error to an error reporting service
    console.error("ErrorBoundary caught an error", error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      // You can render any custom fallback UI
      return (
        <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', minHeight: '100vh', padding: '20px' }}>
          <div className="glass-panel" style={{ textAlign: 'center', maxWidth: '500px' }}>
            <h2 style={{ color: 'var(--danger)', marginBottom: '16px' }}>Oops, something went wrong.</h2>
            <p style={{ color: 'var(--text-muted)', marginBottom: '24px' }}>
              We're sorry, but the application encountered an unexpected error. 
            </p>
            <div style={{ background: 'rgba(239, 68, 68, 0.1)', padding: '16px', borderRadius: '8px', marginBottom: '24px', textAlign: 'left', overflowX: 'auto' }}>
              <code style={{ color: '#FCA5A5', fontSize: '0.85rem' }}>
                {this.state.error?.toString()}
              </code>
            </div>
            <button 
              className="btn btn-primary" 
              onClick={() => window.location.reload()}
            >
              Reload Application
            </button>
          </div>
        </div>
      );
    }

    return this.props.children; 
  }
}

export default ErrorBoundary;
