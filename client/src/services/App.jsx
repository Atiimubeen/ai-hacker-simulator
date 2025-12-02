// client/src/App.jsx
import { useState } from 'react';
import './App.css';
import Dashboard from './components/Dashboard';
import api from './services/api';

function App() {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  // Handle URL input change
  const handleUrlChange = (e) => {
    setUrl(e.target.value);
    setError(null);
  };

  // Handle scan submission
  const handleScan = async () => {
    if (!url) {
      setError('Please enter a valid URL');
      return;
    }

    setLoading(true);
    setError(null);
    setResults(null);

    try {
      console.log('Starting analysis for:', url);
      const data = await api.analyzeUrl(url);
      console.log('Analysis completed:', data);
      setResults(data);
    } catch (err) {
      console.error('Scan error:', err);
      setError(err.response?.data?.message || 'Failed to analyze URL. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  // Handle Enter key press
  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleScan();
    }
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>🛡️ AI Hacker Simulator</h1>
        <p className="subtitle">Ethical Hacking & Vulnerability Analysis System</p>
      </header>

      <div className="container">
        {/* URL Input Section */}
        <div className="input-section">
          <div className="input-group">
            <input
              type="text"
              className="url-input"
              placeholder="Enter website URL (e.g., https://example.com)"
              value={url}
              onChange={handleUrlChange}
              onKeyPress={handleKeyPress}
              disabled={loading}
            />
            <button 
              className="scan-button" 
              onClick={handleScan}
              disabled={loading}
            >
              {loading ? '⏳ Scanning...' : '🔍 Start Scan'}
            </button>
          </div>
          
          {error && (
            <div className="error-message">
              ❌ {error}
            </div>
          )}
        </div>

        {/* Loading State */}
        {loading && (
          <div className="loading-container">
            <div className="loading-spinner"></div>
            <p>Analyzing security vulnerabilities...</p>
            <div className="loading-steps">
              <div className="step">✓ Scanning website headers</div>
              <div className="step">✓ Detecting vulnerabilities</div>
              <div className="step">⏳ Simulating attacks</div>
              <div className="step">⏳ Generating fix recommendations</div>
            </div>
          </div>
        )}

        {/* Results Dashboard */}
        {results && !loading && (
          <Dashboard results={results} />
        )}

        {/* Initial State - Show Instructions */}
        {!results && !loading && !error && (
          <div className="welcome-section">
            <h2>Welcome to AI Hacker Simulator</h2>
            <p>Enter a website URL above to start security analysis</p>
            <div className="features">
              <div className="feature">
                <span className="feature-icon">🔍</span>
                <h3>Recon Agent</h3>
                <p>Scans for vulnerabilities</p>
              </div>
              <div className="feature">
                <span className="feature-icon">⚔️</span>
                <h3>Exploit Agent</h3>
                <p>Simulates safe attacks</p>
              </div>
              <div className="feature">
                <span className="feature-icon">🛡️</span>
                <h3>Defense Agent</h3>
                <p>Suggests security fixes</p>
              </div>
            </div>
          </div>
        )}
      </div>

      <footer className="app-footer">
        <p>Powered by Multi-Agent AI System | OWASP Top 10 Compliant</p>
      </footer>
    </div>
  );
}

export default App;
