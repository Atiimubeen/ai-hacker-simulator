// client/src/components/AttackSimulation.jsx
import { useState } from 'react';

function AttackSimulation({ data }) {
  const exploits = data.exploits || [];
  const scenarios = data.attack_scenarios || [];
  const [expandedExploit, setExpandedExploit] = useState(null);

  // Toggle exploit details
  const toggleExploit = (index) => {
    setExpandedExploit(expandedExploit === index ? null : index);
  };

  return (
    <div className="attack-simulation">
      <h2>⚔️ Attack Simulation Report</h2>
      
      {/* Exploitability Score */}
      <div className="score-banner">
        <h3>Exploitability Score</h3>
        <div className="large-score">{data.exploitability_score || 0}/100</div>
        <p>
          {data.exploitability_score > 70 ? '🔴 Highly Exploitable' : 
           data.exploitability_score > 40 ? '🟡 Moderately Exploitable' : 
           '🟢 Low Exploitability'}
        </p>
      </div>

      {/* Attack Scenarios */}
      {scenarios.length > 0 && (
        <div className="info-section">
          <h3>Attack Scenarios ({scenarios.length})</h3>
          <div className="scenarios-grid">
            {scenarios.map((scenario, index) => (
              <div key={index} className={`scenario-card severity-${scenario.severity?.toLowerCase()}`}>
                <h4>{scenario.attack}</h4>
                <p className="scenario-desc">{scenario.description}</p>
                <div className="scenario-steps">
                  <strong>Attack Steps:</strong>
                  <ol>
                    {scenario.steps?.map((step, idx) => (
                      <li key={idx}>{step}</li>
                    ))}
                  </ol>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Exploits List with Accordion */}
      <div className="info-section">
        <h3>Simulated Exploits ({exploits.length})</h3>
        {exploits.length > 0 ? (
          <div className="exploits-list">
            {exploits.map((exploit, index) => (
              <div key={index} className="exploit-accordion">
                <div 
                  className={`exploit-header ${expandedExploit === index ? 'active' : ''}`}
                  onClick={() => toggleExploit(index)}
                >
                  <div className="exploit-title">
                    <span className="exploit-icon">🎯</span>
                    <span>{exploit.attack_type}</span>
                  </div>
                  <div className="exploit-meta">
                    <span className={`severity-badge severity-${exploit.severity?.toLowerCase()}`}>
                      {exploit.severity}
                    </span>
                    <span className={`likelihood-badge ${exploit.likelihood?.toLowerCase()}`}>
                      {exploit.likelihood} Likelihood
                    </span>
                    <span className="expand-icon">
                      {expandedExploit === index ? '▼' : '▶'}
                    </span>
                  </div>
                </div>

                {expandedExploit === index && (
                  <div className="exploit-details">
                    <div className="detail-section">
                      <h4>Vulnerability</h4>
                      <p>{exploit.vulnerability}</p>
                    </div>

                    <div className="detail-section">
                      <h4>Exploit Method</h4>
                      <p>{exploit.exploit_method}</p>
                    </div>

                    <div className="detail-section">
                      <h4>Attack Vector</h4>
                      <p><strong>Description:</strong> {exploit.attack_vector?.description}</p>
                      <p><strong>Example Payload:</strong></p>
                      <code className="payload-code">{exploit.attack_vector?.example_payload}</code>
                      <p><strong>Impact:</strong> {exploit.attack_vector?.impact}</p>
                    </div>

                    <div className="detail-section">
                      <h4>Proof of Concept</h4>
                      <pre className="poc-code">{exploit.proof_of_concept}</pre>
                    </div>

                    <div className="detail-section exploitable-status">
                      <strong>Exploitable:</strong> {exploit.exploitable ? '✅ Yes' : '❌ No'}
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        ) : (
          <p className="no-exploits">✅ No exploitable vulnerabilities found!</p>
        )}
      </div>
    </div>
  );
}

export default AttackSimulation;
