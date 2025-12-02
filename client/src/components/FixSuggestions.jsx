// client/src/components/FixSuggestions.jsx
import { useState } from 'react';

function FixSuggestions({ data }) {
  const recommendations = data.recommendations || [];
  const priorityFixes = data.priority_fixes || [];
  const codeSnippets = data.code_snippets || {};
  const [expandedRec, setExpandedRec] = useState(null);
  const [activeSnippet, setActiveSnippet] = useState('flask_security_headers');

  // Toggle recommendation details
  const toggleRecommendation = (index) => {
    setExpandedRec(expandedRec === index ? null : index);
  };

  // Copy code to clipboard
  const copyToClipboard = (code) => {
    navigator.clipboard.writeText(code);
    alert('Code copied to clipboard!');
  };

  return (
    <div className="fix-suggestions">
      <h2>🛡️ Defense & Fix Recommendations</h2>
      
      {/* Security Score */}
      <div className="score-banner success">
        <h3>Overall Security Score</h3>
        <div className="large-score">{data.overall_security_score || 0}/100</div>
        <p>
          {data.overall_security_score > 70 ? '🟢 Good Security' : 
           data.overall_security_score > 40 ? '🟡 Fair Security' : 
           '🔴 Poor Security'}
        </p>
      </div>

      {/* Priority Fixes */}
      {priorityFixes.length > 0 && (
        <div className="info-section priority-section">
          <h3>🚨 Priority Fixes ({priorityFixes.length})</h3>
          <p className="section-subtitle">Fix these vulnerabilities first</p>
          <div className="priority-list">
            {priorityFixes.map((fix, index) => (
              <div key={index} className={`priority-card priority-${fix.priority?.toLowerCase()}`}>
                <div className="priority-header">
                  <span className="priority-number">#{index + 1}</span>
                  <span className={`priority-badge priority-${fix.priority?.toLowerCase()}`}>
                    {fix.priority} Priority
                  </span>
                </div>
                <h4>{fix.vulnerability}</h4>
                <p className="fix-preview">{fix.recommendation?.substring(0, 100)}...</p>
                <div className="fix-meta">
                  <span>⏱️ Effort: {fix.estimated_effort}</span>
                  <span>🔧 Type: {fix.fix_type}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Code Snippets */}
      {Object.keys(codeSnippets).length > 0 && (
        <div className="info-section">
          <h3>💻 Code Examples</h3>
          <div className="snippet-tabs">
            {Object.keys(codeSnippets).map((key) => (
              <button
                key={key}
                className={`snippet-tab ${activeSnippet === key ? 'active' : ''}`}
                onClick={() => setActiveSnippet(key)}
              >
                {key.replace(/_/g, ' ').toUpperCase()}
              </button>
            ))}
          </div>
          <div className="snippet-container">
            <button 
              className="copy-button"
              onClick={() => copyToClipboard(codeSnippets[activeSnippet])}
            >
              📋 Copy Code
            </button>
            <pre className="code-snippet">
              <code>{codeSnippets[activeSnippet]}</code>
            </pre>
          </div>
        </div>
      )}

      {/* All Recommendations with Accordion */}
      <div className="info-section">
        <h3>All Recommendations ({recommendations.length})</h3>
        {recommendations.length > 0 ? (
          <div className="recommendations-list">
            {recommendations.map((rec, index) => (
              <div key={index} className="recommendation-accordion">
                <div 
                  className={`rec-header ${expandedRec === index ? 'active' : ''}`}
                  onClick={() => toggleRecommendation(index)}
                >
                  <div className="rec-title">
                    <span className="rec-icon">🔧</span>
                    <span>{rec.vulnerability}</span>
                  </div>
                  <div className="rec-meta">
                    <span className={`severity-badge severity-${rec.severity?.toLowerCase()}`}>
                      {rec.severity}
                    </span>
                    <span className={`priority-badge priority-${rec.priority?.toLowerCase()}`}>
                      {rec.priority}
                    </span>
                    <span className="expand-icon">
                      {expandedRec === index ? '▼' : '▶'}
                    </span>
                  </div>
                </div>

                {expandedRec === index && (
                  <div className="rec-details">
                    <div className="detail-section">
                      <h4>Recommendation</h4>
                      <pre className="recommendation-text">{rec.recommendation}</pre>
                    </div>

                    <div className="detail-section">
                      <h4>Fix Information</h4>
                      <div className="fix-info-grid">
                        <div className="fix-info-item">
                          <strong>Severity:</strong> {rec.severity}
                        </div>
                        <div className="fix-info-item">
                          <strong>Priority:</strong> {rec.priority}
                        </div>
                        <div className="fix-info-item">
                          <strong>Estimated Effort:</strong> {rec.estimated_effort}
                        </div>
                        <div className="fix-info-item">
                          <strong>Fix Type:</strong> {rec.fix_type}
                        </div>
                      </div>
                    </div>

                    {rec.owasp_reference && (
                      <div className="detail-section owasp-ref">
                        <strong>OWASP Reference:</strong> {rec.owasp_reference}
                      </div>
                    )}
                  </div>
                )}
              </div>
            ))}
          </div>
        ) : (
          <p className="no-recs">✅ No recommendations needed - Site is secure!</p>
        )}
      </div>
    </div>
  );
}

export default FixSuggestions;
