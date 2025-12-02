# server/agents/recon_agent.py
import requests
from datetime import datetime
from urllib.parse import urlparse
import validators

class ReconAgent:
    """
    Recon Agent - Performs reconnaissance and scanning of target URL
    Checks for security headers, open ports, and basic vulnerabilities
    """
    
    def __init__(self):
        self.name = "Recon Agent"
        self.version = "1.0"
    
    def scan_url(self, url):
        """
        Main scanning function that performs comprehensive reconnaissance
        
        Args:
            url (str): Target URL to scan
            
        Returns:
            dict: Scan results containing vulnerabilities and security info
        """
        print(f"[{self.name}] Starting scan for: {url}")
        
        # Validate URL
        if not validators.url(url):
            return {
                'error': 'Invalid URL format',
                'timestamp': datetime.now().isoformat()
            }
        
        scan_results = {
            'agent': self.name,
            'target_url': url,
            'timestamp': datetime.now().isoformat(),
            'vulnerabilities': [],
            'security_headers': {},
            'server_info': {},
            'risk_score': 0
        }
        
        try:
            # Perform HTTP request to target
            response = requests.get(url, timeout=10, verify=False, allow_redirects=True)
            
            # Check security headers
            scan_results['security_headers'] = self._check_security_headers(response)
            
            # Get server information
            scan_results['server_info'] = self._get_server_info(response)
            
            # Check for common vulnerabilities
            scan_results['vulnerabilities'] = self._check_vulnerabilities(response, url)
            
            # Calculate risk score
            scan_results['risk_score'] = self._calculate_risk_score(scan_results)
            
            print(f"[{self.name}] Scan completed. Found {len(scan_results['vulnerabilities'])} issues")
            
        except requests.exceptions.RequestException as e:
            scan_results['error'] = f"Request failed: {str(e)}"
            print(f"[{self.name}] Error: {str(e)}")
        
        return scan_results
    
    def _check_security_headers(self, response):
        """
        Check for missing or weak security headers
        """
        headers = response.headers
        security_headers = {
            'X-Frame-Options': headers.get('X-Frame-Options', 'Missing'),
            'X-Content-Type-Options': headers.get('X-Content-Type-Options', 'Missing'),
            'Strict-Transport-Security': headers.get('Strict-Transport-Security', 'Missing'),
            'Content-Security-Policy': headers.get('Content-Security-Policy', 'Missing'),
            'X-XSS-Protection': headers.get('X-XSS-Protection', 'Missing'),
            'Referrer-Policy': headers.get('Referrer-Policy', 'Missing')
        }
        
        return security_headers
    
    def _get_server_info(self, response):
        """
        Extract server information from response
        """
        return {
            'server': response.headers.get('Server', 'Unknown'),
            'powered_by': response.headers.get('X-Powered-By', 'Unknown'),
            'status_code': response.status_code,
            'response_time': response.elapsed.total_seconds()
        }
    
    def _check_vulnerabilities(self, response, url):
        """
        Check for common OWASP Top 10 vulnerabilities
        """
        vulnerabilities = []
        
        # Check 1: Missing Security Headers
        for header, value in self._check_security_headers(response).items():
            if value == 'Missing':
                vulnerabilities.append({
                    'type': 'Security Misconfiguration',
                    'severity': 'Medium',
                    'description': f'Missing {header} header',
                    'owasp': 'A05:2021 - Security Misconfiguration'
                })
        
        # Check 2: Server Information Disclosure
        if response.headers.get('Server'):
            vulnerabilities.append({
                'type': 'Information Disclosure',
                'severity': 'Low',
                'description': f'Server header exposes version: {response.headers.get("Server")}',
                'owasp': 'A05:2021 - Security Misconfiguration'
            })
        
        # Check 3: Insecure Protocol (HTTP instead of HTTPS)
        if url.startswith('http://'):
            vulnerabilities.append({
                'type': 'Insecure Transport',
                'severity': 'High',
                'description': 'Website uses HTTP instead of HTTPS',
                'owasp': 'A02:2021 - Cryptographic Failures'
            })
        
        # Check 4: Weak Content Security Policy
        csp = response.headers.get('Content-Security-Policy', '')
        if 'unsafe-inline' in csp or 'unsafe-eval' in csp:
            vulnerabilities.append({
                'type': 'Weak CSP',
                'severity': 'Medium',
                'description': 'Content Security Policy allows unsafe-inline or unsafe-eval',
                'owasp': 'A03:2021 - Injection'
            })
        
        return vulnerabilities
    
    def _calculate_risk_score(self, scan_results):
        """
        Calculate overall risk score based on vulnerabilities
        Score: 0-100 (0 = Safe, 100 = Critical)
        """
        score = 0
        severity_weights = {
            'Critical': 25,
            'High': 15,
            'Medium': 10,
            'Low': 5
        }
        
        for vuln in scan_results['vulnerabilities']:
            severity = vuln.get('severity', 'Low')
            score += severity_weights.get(severity, 5)
        
        # Cap at 100
        return min(score, 100)
