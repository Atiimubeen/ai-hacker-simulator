// client/src/components/ScanResults.jsx
import { Pie } from 'react-chartjs-2';
import { Chart as ChartJS, ArcElement, Tooltip, Legend } from 'chart.js';

// Register Chart.js components
ChartJS.register(ArcElement, Tooltip, Legend);

function ScanResults({ data }) {
  const vulnerabilities = data.vulnerabilities || [];
  const securityHeaders = data.security_headers || {};
  const serverInfo = data.server_info || {};

  // Prepare chart data for severity distribution
  const severityCount = {
    Critical: 0,
    High: 0,
    Medium: 0,
    Low: 0
  };

  vulnerabilities.forEach(vuln => {
    const severity = vuln.severity || 'Low';
    severityCount[severity]++;
  });

  const chartData = {
    labels: ['Critical', 'High', 'Medium', 'Low'],
    datasets: [{
      label: 'Vulnerability Distribution',
      data: [
        severityCount.Critical,
        severityCount.High,
        severityCount.Medium,
        severityCount.Low
      ],
      backgroundColor: [
        'rgba(255, 99, 132, 0.8)',   // Red for Critical
        'rgba(255, 159, 64, 0.8)',   // Orange for High
        'rgba(255, 205, 86, 0.8)',   // Yellow for Medium
        'rgba(75, 192, 192, 0.8)',   // Green for Low
      ],
      borderColor: [
        'rgb(255, 99, 132)',
        'rgb(255, 159, 64)',
        'rgb(255, 205, 86)',
        'rgb(75, 192, 192)',
      ],
      borderWidth: 2
    }]
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'bottom',
      },
      title: {
        display: true,
        text: 'Vulnerability Severity Distribution'
      }
    }
  };

  return (
    <div className="scan-results">
      <h2>🔍 Reconnaissance Report</h2>
      
      {/* Vulnerability Chart */}
      <div className="chart-container">
        <Pie data={chartData} options={chartOptions} />
      </div>

      {/* Server Information */}
      <div className="info-section">
        <h3>Server Information</h3>
        <div className="info-grid">
          <div className="info-item">
            <strong>Server:</strong> {serverInfo.server || 'Unknown'}
          </div>
          <div className="info-item">
            <strong>Powered By:</strong> {serverInfo.powered_by || 'Unknown'}
          </div>
          <div className="info-item">
            <strong>Status Code:</strong> {serverInfo.status_code || 'N/A'}
          </div>
          <div className="info-item">
            <strong>Response Time:</strong> {serverInfo.response_time || 'N/A'}s
          </div>
        </div>
      </div>

      {/* Security Headers */}
      <div className="info-section">
        <h3>Security Headers</h3>
        <table className="headers-table">
          <thead>
            <tr>
              <th>Header</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {Object.entries(securityHeaders).map(([header, value]) => (
              <tr key={header}>
                <td>{header}</td>
                <td className={value === 'Missing' ? 'status-missing' : 'status-present'}>
                  {value === 'Missing' ? '❌ Missing' : '✅ Present'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Vulnerabilities List */}
      <div className="info-section">
        <h3>Detected Vulnerabilities ({vulnerabilities.length})</h3>
        {vulnerabilities.length > 0 ? (
          <div className="vulnerabilities-list">
            {vulnerabilities.map((vuln, index) => (
              <div key={index} className={`vuln-item severity-${vuln.severity?.toLowerCase()}`}>
                <div className="vuln-header">
                  <span className="vuln-type">{vuln.type}</span>
                  <span className={`vuln-severity severity-${vuln.severity?.toLowerCase()}`}>
                    {vuln.severity}
                  </span>
                </div>
                <p className="vuln-description">{vuln.description}</p>
                <p className="vuln-owasp">{vuln.owasp}</p>
              </div>
            ))}
          </div>
        ) : (
          <p className="no-vulns">✅ No vulnerabilities detected!</p>
        )}
      </div>
    </div>
  );
}

export default ScanResults;
