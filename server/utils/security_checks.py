# server/utils/security_checks.py
import re
from urllib.parse import urlparse

class SecurityChecker:
    """
    Utility class for common security checks and validations
    """
    
    @staticmethod
    def is_valid_url(url):
        """
        Validate URL format
        """
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except:
            return False
    
    @staticmethod
    def check_sql_injection_patterns(input_string):
        """
        Check for common SQL injection patterns
        """
        sql_patterns = [
            r"(\bUNION\b.*\bSELECT\b)",
            r"(\bOR\b.*=.*)",
            r"(;.*DROP\b.*\bTABLE)",
            r"(--)",
            r"(/\*.*\*/)",
            r"(\bEXEC\b|\bEXECUTE\b)",
        ]
        
        for pattern in sql_patterns:
            if re.search(pattern, input_string, re.IGNORECASE):
                return True
        return False
    
    @staticmethod
    def check_xss_patterns(input_string):
        """
        Check for common XSS patterns
        """
        xss_patterns = [
            r"<script[^>]*>.*?</script>",
            r"javascript:",
            r"onerror=",
            r"onload=",
            r"<iframe",
            r"<img[^>]+src",
        ]
        
        for pattern in xss_patterns:
            if re.search(pattern, input_string, re.IGNORECASE):
                return True
        return False
    
    @staticmethod
    def sanitize_input(input_string):
        """
        Basic input sanitization
        """
        if not isinstance(input_string, str):
            return str(input_string)
        
        # Remove potentially dangerous characters
        sanitized = re.sub(r'[<>"\';(){}]', '', input_string)
        return sanitized.strip()
    
    @staticmethod
    def generate_security_report(vulnerabilities):
        """
        Generate a summary security report
        """
        severity_count = {
            'Critical': 0,
            'High': 0,
            'Medium': 0,
            'Low': 0
        }
        
        for vuln in vulnerabilities:
            severity = vuln.get('severity', 'Low')
            severity_count[severity] = severity_count.get(severity, 0) + 1
        
        return {
            'total_vulnerabilities': len(vulnerabilities),
            'severity_distribution': severity_count,
            'critical_count': severity_count['Critical'],
            'high_count': severity_count['High']
        }
