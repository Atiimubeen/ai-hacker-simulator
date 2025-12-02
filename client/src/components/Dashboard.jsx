// client/src/components/Dashboard.jsx
import { useState } from 'react';
import ScanResults from './ScanResults';
import AttackSimulation from './AttackSimulation';
import FixSuggestions from './FixSuggestions';

function Dashboard({ results }) {
  const [activeTab, setActiveTab] = useState('scan');

  // Extract data from results
  const scanData = results.scan || {};
  const exploitData = results.exploits || {};
  const defenseData = results.defense || {};

  return (
    <div className="dashboard">
      {/* Summary Cards */}
      <div className="summary-cards">
        <div className="card risk-card">
          <h3>Risk Score</h3>
          <div className="score">{scanData.risk_score || 0}/100</div>
          <p className="score-label">
            {scanData.risk_score > 70 ? '🔴 High Risk' : 
             scanData.risk_score > 40 ? '🟡 Medium Risk' : 
             '🟢 Low Risk'}
          </p>
        </div>

        <div className="card vuln-card">
          <h3>Vulnerabilities</h3>
          <div className="score">{scanData.vulnerabilities?.length || 0}</div>
          <p className="score-label">Issues Found</p>
        </div>

        <div className="card exploit-card">
          <h3>Exploitability</h3>
          <div className="score">{exploitData.exploitability_score || 0}/100</div>
          <p className="score-label">Attack Risk</p>
        </div>

        <div className="card security-card">
          <h3>Security Score</h3>
          <div className="score">{defenseData.overall_security_score || 0}/100</div>
          <p className="score-label">
            {defenseData.overall_security_score > 70 ? '🟢 Good' : 
             defenseData.overall_security_score > 40 ? '🟡 Fair' : 
             '🔴 Poor'}
          </p>
        </div>
      </div>

      {/* Tabs Navigation */}
      <div className="tabs">
        <button 
          className={`tab ${activeTab === 'scan' ? 'active' : ''}`}
          onClick={() => setActiveTab('scan')}
        >
          🔍 Scan Results
        </button>
        <button 
          className={`tab ${activeTab === 'exploit' ? 'active' : ''}`}
          onClick={() => setActiveTab('exploit')}
        >
          ⚔️ Attack Simulation
        </button>
        <button 
          className={`tab ${activeTab === 'defense' ? 'active' : ''}`}
          onClick={() => setActiveTab('defense')}
        >
          🛡️ Fix Suggestions
        </button>
      </div>

      {/* Tab Content */}
      <div className="tab-content">
        {activeTab === 'scan' && <ScanResults data={scanData} />}
        {activeTab === 'exploit' && <AttackSimulation data={exploitData} />}
        {activeTab === 'defense' && <FixSuggestions data={defenseData} />}
      </div>
    </div>
  );
}

export default Dashboard;
