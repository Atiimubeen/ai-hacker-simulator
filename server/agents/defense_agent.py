# server/agents/defense_agent.py
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import Gemini API
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    print("[WARNING] google-generativeai not installed. Defense Agent will use fallback mode.")


class DefenseAgent:
    """
    Defense Agent - Uses AI to generate fix suggestions and security recommendations
    Leverages Gemini Pro API for intelligent vulnerability remediation advice
    """
    
    def __init__(self):
        self.name = "Defense Agent"
        self.version = "1.0"
        self.gemini_configured = False
        
        # Configure Gemini API if available
        if GEMINI_AVAILABLE:
            api_key = os.getenv('GEMINI_API_KEY')
            if api_key and api_key != 'AIzaSyDgH6AlHjsIfZeBiR6yvwHa45GznMOiYQY':
                try:
                    genai.configure(api_key=api_key)
                    self.model = genai.GenerativeModel('gemini-pro')
                    self.gemini_configured = True
                    print(f"[{self.name}] Gemini API configured successfully")
                except Exception as e:
                    print(f"[{self.name}] Failed to configure Gemini: {e}")
            else:
                print(f"[{self.name}] GEMINI_API_KEY not set. Using fallback mode.")
    
    def suggest_fixes(self, exploit_results):
        """
        Generate fix suggestions based on exploit results
        
        Args:
            exploit_results (dict): Results from Exploit Agent
            
        Returns:
            dict: Defense recommendations with code fixes and explanations
        """
        print(f"[{self.name}] Generating fix suggestions...")
        
        if 'error' in exploit_results:
            return {
                'agent': self.name,
                'timestamp': datetime.now().isoformat(),
                'error': 'Cannot generate fixes - exploit simulation failed',
                'recommendations': []
            }
        
        defense_results = {
            'agent': self.name,
            'timestamp': datetime.now().isoformat(),
            'target_url': exploit_results.get('target_url'),
            'recommendations': [],
            'priority_fixes': [],
            'code_snippets': {},
            'overall_security_score': 0
        }
        
        exploits = exploit_results.get('exploits', [])
        
        # Generate fix recommendations for each exploit
        for exploit in exploits:
            fix_recommendation = self._generate_fix_recommendation(exploit)
            defense_results['recommendations'].append(fix_recommendation)
        
        # Prioritize fixes based on severity
        defense_results['priority_fixes'] = self._prioritize_fixes(
            defense_results['recommendations']
        )
        
        # Generate code snippets for common fixes
        defense_results['code_snippets'] = self._generate_code_snippets(exploits)
        
        # Calculate overall security score
        defense_results['overall_security_score'] = self._calculate_security_score(
            exploit_results.get('exploitability_score', 0)
        )
        
        print(f"[{self.name}] Generated {len(defense_results['recommendations'])} recommendations")
        
        return defense_results
    
    def _generate_fix_recommendation(self, exploit):
        """
        Generate detailed fix recommendation for an exploit
        Uses Gemini API if available, otherwise fallback to predefined fixes
        """
        vulnerability = exploit.get('vulnerability', '')
        attack_type = exploit.get('attack_type', '')
        severity = exploit.get('severity', 'Low')
        
        # Try using Gemini API for intelligent suggestions
        if self.gemini_configured:
            try:
                ai_suggestion = self._get_gemini_suggestion(exploit)
                if ai_suggestion:
                    return ai_suggestion
            except Exception as e:
                print(f"[{self.name}] Gemini API error: {e}. Using fallback.")
        
        # Fallback to predefined recommendations
        return self._get_fallback_recommendation(exploit)
    
    def _get_gemini_suggestion(self, exploit):
        """
        Use Gemini API to generate intelligent fix suggestions
        """
        prompt = f"""
You are a cybersecurity expert. Analyze this vulnerability and provide a fix.

Vulnerability: {exploit.get('vulnerability')}
Attack Type: {exploit.get('attack_type')}
Severity: {exploit.get('severity')}
Attack Vector: {exploit.get('attack_vector', {}).get('description', 'N/A')}

Provide:
1. Clear explanation of the risk
2. Step-by-step fix instructions
3. Code example (if applicable)
4. OWASP reference

Keep response under 200 words and technical.
"""
        
        try:
            response = self.model.generate_content(prompt)
            
            if response and response.text:
                return {
                    'vulnerability': exploit.get('vulnerability'),
                    'severity': exploit.get('severity'),
                    'fix_type': 'AI-Generated',
                    'recommendation': response.text,
                    'priority': self._get_priority_level(exploit.get('severity')),
                    'estimated_effort': 'Medium',
                    'owasp_reference': exploit.get('attack_vector', {}).get('impact', '')
                }
        except Exception as e:
            print(f"[{self.name}] Gemini generation failed: {e}")
            return None
    
    def _get_fallback_recommendation(self, exploit):
        """
        Provide predefined fix recommendations when AI is unavailable
        """
        attack_type = exploit.get('attack_type', '')
        
        # Predefined fix templates
        fix_templates = {
            'Security Misconfiguration': {
                'recommendation': self._fix_security_headers(exploit),
                'estimated_effort': 'Low',
                'priority': self._get_priority_level(exploit.get('severity'))
            },
            'Information Disclosure': {
                'recommendation': self._fix_info_disclosure(),
                'estimated_effort': 'Low',
                'priority': 'Medium'
            },
            'Man-in-the-Middle (MITM)': {
                'recommendation': self._fix_insecure_transport(),
                'estimated_effort': 'Medium',
                'priority': 'Critical'
            },
            'Cross-Site Scripting (XSS)': {
                'recommendation': self._fix_xss(),
                'estimated_effort': 'Medium',
                'priority': 'High'
            }
        }
        
        fix_info = fix_templates.get(attack_type, {
            'recommendation': 'Review and fix this vulnerability according to OWASP guidelines.',
            'estimated_effort': 'Medium',
            'priority': 'Medium'
        })
        
        return {
            'vulnerability': exploit.get('vulnerability'),
            'severity': exploit.get('severity'),
            'fix_type': 'Standard',
            'recommendation': fix_info['recommendation'],
            'priority': fix_info['priority'],
            'estimated_effort': fix_info['estimated_effort'],
            'owasp_reference': f"OWASP Top 10 - {attack_type}"
        }
    
    def _fix_security_headers(self, exploit):
        """Fix for missing security headers"""
        header_name = exploit.get('vulnerability', '').replace('Missing ', '').replace(' header', '')
        
        fixes = {
            'X-Frame-Options': """
Add X-Frame-Options header to prevent clickjacking:
- Apache: Header always set X-Frame-Options "SAMEORIGIN"
- Nginx: add_header X-Frame-Options "SAMEORIGIN" always;
- Flask: response.headers['X-Frame-Options'] = 'SAMEORIGIN'
""",
            'X-Content-Type-Options': """
Add X-Content-Type-Options to prevent MIME sniffing:
- Apache: Header always set X-Content-Type-Options "nosniff"
- Nginx: add_header X-Content-Type-Options "nosniff" always;
- Flask: response.headers['X-Content-Type-Options'] = 'nosniff'
""",
            'Content-Security-Policy': """
Implement Content Security Policy:
- Start with: Content-Security-Policy: default-src 'self'
- Test with: Content-Security-Policy-Report-Only
- Gradually tighten policy
- Flask: response.headers['Content-Security-Policy'] = "default-src 'self'"
""",
            'Strict-Transport-Security': """
Enable HSTS (HTTP Strict Transport Security):
- Apache: Header always set Strict-Transport-Security "max-age=31536000; includeSubDomains"
- Nginx: add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
- Flask: response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
"""
        }
        
        return fixes.get(header_name, "Add appropriate security headers to your web server configuration.")
    
    def _fix_info_disclosure(self):
        """Fix for information disclosure"""
        return """
Remove or obfuscate server version information:
1. Apache: Set 'ServerTokens Prod' and 'ServerSignature Off' in httpd.conf
2. Nginx: Set 'server_tokens off;' in nginx.conf
3. Flask: Use custom error handlers to avoid exposing framework info
4. Remove X-Powered-By headers in your application
"""
    
    def _fix_insecure_transport(self):
        """Fix for HTTP/HTTPS issues"""
        return """
Enforce HTTPS for all connections:
1. Obtain SSL/TLS certificate (Let's Encrypt is free)
2. Configure web server to use HTTPS
3. Redirect all HTTP traffic to HTTPS
4. Enable HSTS header (Strict-Transport-Security)
5. Update all internal links to use HTTPS
6. Test with SSL Labs (ssllabs.com/ssltest)
"""
    
    def _fix_xss(self):
        """Fix for XSS vulnerabilities"""
        return """
Implement XSS protection:
1. Input Validation: Validate and sanitize all user inputs
2. Output Encoding: Encode data before rendering in HTML
3. Content Security Policy: Implement strict CSP
4. Use framework protection: Enable built-in XSS filters
5. HTTPOnly Cookies: Set HTTPOnly flag on session cookies
6. Avoid inline JavaScript: Use external JS files
"""
    
    def _generate_code_snippets(self, exploits):
        """Generate code examples for common fixes"""
        snippets = {}
        
        # Flask security headers middleware
        snippets['flask_security_headers'] = """
# Flask Security Headers Middleware
from flask import Flask, make_response

app = Flask(__name__)

@app.after_request
def add_security_headers(response):
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    return response
"""
        
        # Express.js security headers
        snippets['express_security_headers'] = """
// Express.js Security Headers with Helmet
const express = require('express');
const helmet = require('helmet');

const app = express();

app.use(helmet());
app.use(helmet.contentSecurityPolicy({
    directives: {
        defaultSrc: ["'self'"],
        scriptSrc: ["'self'"],
        styleSrc: ["'self'"]
    }
}));
"""
        
        return snippets
    
    def _prioritize_fixes(self, recommendations):
        """Prioritize fixes based on severity and effort"""
        priority_order = {'Critical': 1, 'High': 2, 'Medium': 3, 'Low': 4}
        
        sorted_recs = sorted(
            recommendations,
            key=lambda x: priority_order.get(x.get('priority', 'Medium'), 3)
        )
        
        return sorted_recs[:5]  # Top 5 priority fixes
    
    def _get_priority_level(self, severity):
        """Convert severity to priority level"""
        mapping = {
            'Critical': 'Critical',
            'High': 'High',
            'Medium': 'Medium',
            'Low': 'Low'
        }
        return mapping.get(severity, 'Medium')
    
    def _calculate_security_score(self, exploitability_score):
        """
        Calculate overall security score (0-100, higher is better)
        Inverse of exploitability score
        """
        return max(0, 100 - exploitability_score)
