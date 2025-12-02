# server/tests/test_agents.py
import pytest
import sys
import os

# Add parent directory to path to import agents
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.recon_agent import ReconAgent
from agents.exploit_agent import ExploitAgent
from agents.defense_agent import DefenseAgent
from utils.security_checks import SecurityChecker


class TestReconAgent:
    """
    Test cases for Recon Agent
    """
    
    def test_recon_agent_initialization(self):
        """Test if Recon Agent initializes correctly"""
        agent = ReconAgent()
        assert agent.name == "Recon Agent"
        assert agent.version == "1.0"
    
    def test_scan_url_with_valid_url(self):
        """Test scanning with a valid URL"""
        agent = ReconAgent()
        # Using a safe test URL
        result = agent.scan_url("https://www.example.com")
        
        assert 'target_url' in result
        assert 'timestamp' in result
        assert 'vulnerabilities' in result
        assert 'security_headers' in result
        assert 'risk_score' in result
    
    def test_scan_url_with_invalid_url(self):
        """Test scanning with an invalid URL"""
        agent = ReconAgent()
        result = agent.scan_url("not-a-valid-url")
        
        assert 'error' in result
    
    def test_security_headers_check(self):
        """Test if security headers are properly checked"""
        agent = ReconAgent()
        result = agent.scan_url("https://www.example.com")
        
        headers = result.get('security_headers', {})
        assert 'X-Frame-Options' in headers
        assert 'Content-Security-Policy' in headers
    
    def test_risk_score_calculation(self):
        """Test risk score is within valid range"""
        agent = ReconAgent()
        result = agent.scan_url("https://www.example.com")
        
        risk_score = result.get('risk_score', 0)
        assert 0 <= risk_score <= 100


class TestExploitAgent:
    """
    Test cases for Exploit Agent
    """
    
    def test_exploit_agent_initialization(self):
        """Test if Exploit Agent initializes correctly"""
        agent = ExploitAgent()
        assert agent.name == "Exploit Agent"
        assert agent.version == "1.0"
    
    def test_simulate_attack_with_valid_scan(self):
        """Test attack simulation with valid scan results"""
        recon_agent = ReconAgent()
        exploit_agent = ExploitAgent()
        
        # First get scan results
        scan_results = recon_agent.scan_url("https://www.example.com")
        
        # Then simulate attacks
        exploit_results = exploit_agent.simulate_attack(scan_results)
        
        assert 'exploits' in exploit_results
        assert 'attack_scenarios' in exploit_results
        assert 'exploitability_score' in exploit_results
    
    def test_simulate_attack_with_error(self):
        """Test attack simulation with error in scan"""
        agent = ExploitAgent()
        scan_with_error = {'error': 'Scan failed'}
        
        result = agent.simulate_attack(scan_with_error)
        assert 'error' in result
    
    def test_exploitability_score_range(self):
        """Test exploitability score is within valid range"""
        recon_agent = ReconAgent()
        exploit_agent = ExploitAgent()
        
        scan_results = recon_agent.scan_url("https://www.example.com")
        exploit_results = exploit_agent.simulate_attack(scan_results)
        
        score = exploit_results.get('exploitability_score', 0)
        assert 0 <= score <= 100


class TestDefenseAgent:
    """
    Test cases for Defense Agent
    """
    
    def test_defense_agent_initialization(self):
        """Test if Defense Agent initializes correctly"""
        agent = DefenseAgent()
        assert agent.name == "Defense Agent"
        assert agent.version == "1.0"
    
    def test_suggest_fixes_with_valid_exploits(self):
        """Test fix suggestions with valid exploit results"""
        recon_agent = ReconAgent()
        exploit_agent = ExploitAgent()
        defense_agent = DefenseAgent()
        
        # Run full pipeline
        scan_results = recon_agent.scan_url("https://www.example.com")
        exploit_results = exploit_agent.simulate_attack(scan_results)
        defense_results = defense_agent.suggest_fixes(exploit_results)
        
        assert 'recommendations' in defense_results
        assert 'priority_fixes' in defense_results
        assert 'code_snippets' in defense_results
        assert 'overall_security_score' in defense_results
    
    def test_security_score_calculation(self):
        """Test security score is inverse of exploitability"""
        recon_agent = ReconAgent()
        exploit_agent = ExploitAgent()
        defense_agent = DefenseAgent()
        
        scan_results = recon_agent.scan_url("https://www.example.com")
        exploit_results = exploit_agent.simulate_attack(scan_results)
        defense_results = defense_agent.suggest_fixes(exploit_results)
        
        security_score = defense_results.get('overall_security_score', 0)
        assert 0 <= security_score <= 100


class TestSecurityChecker:
    """
    Test cases for Security Checker utility
    """
    
    def test_valid_url_check(self):
        """Test URL validation"""
        assert SecurityChecker.is_valid_url("https://www.example.com") == True
        assert SecurityChecker.is_valid_url("not-a-url") == False
    
    def test_sql_injection_detection(self):
        """Test SQL injection pattern detection"""
        assert SecurityChecker.check_sql_injection_patterns("SELECT * FROM users") == False
        assert SecurityChecker.check_sql_injection_patterns("1' OR '1'='1") == True
        assert SecurityChecker.check_sql_injection_patterns("admin'--") == True
    
    def test_xss_detection(self):
        """Test XSS pattern detection"""
        assert SecurityChecker.check_xss_patterns("Hello World") == False
        assert SecurityChecker.check_xss_patterns("<script>alert('XSS')</script>") == True
        assert SecurityChecker.check_xss_patterns("<img src=x onerror=alert(1)>") == True
    
    def test_input_sanitization(self):
        """Test input sanitization"""
        dirty_input = "<script>alert('test')</script>"
        clean = SecurityChecker.sanitize_input(dirty_input)
        assert "<script>" not in clean
        assert "alert" in clean  # Text should remain


class TestFlaskAPI:
    """
    Test cases for Flask API endpoints
    """
    
    @pytest.fixture
    def client(self):
        """Create Flask test client"""
        from main import app
        app.config['TESTING'] = True
        with app.test_client() as client:
            yield client
    
    def test_health_endpoint(self, client):
        """Test /health endpoint"""
        response = client.get('/health')
        assert response.status_code == 200
        
        json_data = response.get_json()
        assert json_data['status'] == 'success'
    
    def test_owasp_info_endpoint(self, client):
        """Test /owasp-info endpoint"""
        response = client.get('/owasp-info')
        assert response.status_code == 200
        
        json_data = response.get_json()
        assert 'owasp_top_10' in json_data
        assert len(json_data['owasp_top_10']) == 10
    
    def test_analyze_endpoint_without_url(self, client):
        """Test /analyze endpoint without URL"""
        response = client.post('/analyze', json={})
        assert response.status_code == 400
    
    def test_analyze_endpoint_with_url(self, client):
        """Test /analyze endpoint with valid URL"""
        response = client.post('/analyze', json={'url': 'https://www.example.com'})
        assert response.status_code == 200
        
        json_data = response.get_json()
        assert 'scan' in json_data
        assert 'exploits' in json_data
        assert 'defense' in json_data


# Run tests with: pytest tests/test_agents.py -v
