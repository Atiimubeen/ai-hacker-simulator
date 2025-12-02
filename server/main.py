# server/main.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os

# Import agents
from agents.recon_agent import ReconAgent
from agents.exploit_agent import ExploitAgent
from agents.defense_agent import DefenseAgent

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Enable CORS (Cross-Origin Resource Sharing)
# This allows React frontend to communicate with Flask backend
CORS(app, origins=[os.getenv('CLIENT_ORIGIN_URL', 'http://localhost:3000')])

# Initialize AI Agents
recon_agent = ReconAgent()
exploit_agent = ExploitAgent()
defense_agent = DefenseAgent()


# Route 1: Health Check (Test if server is running)
@app.route('/health', methods=['GET'])
def health_check():
    """
    Simple health check endpoint to verify server is running
    """
    return jsonify({
        'status': 'success',
        'message': 'AI Hacker Simulator API is running!'
    }), 200


# Route 2: Main Analysis Endpoint
@app.route('/analyze', methods=['POST'])
def analyze_url():
    """
    Main endpoint that orchestrates all three agents:
    1. Recon Agent - Scans the URL
    2. Exploit Agent - Simulates attacks
    3. Defense Agent - Suggests fixes
    """
    try:
        # Get URL from request body
        data = request.get_json()
        
        if not data or 'url' not in data:
            return jsonify({
                'status': 'error',
                'message': 'URL is required in request body'
            }), 400
        
        target_url = data['url']
        
        # Validate URL format
        if not target_url.startswith('http'):
            target_url = 'https://' + target_url
        
        print(f"[INFO] Starting analysis for: {target_url}")
        
        # STEP 1: Recon Agent - Scan the target
        print("[INFO] Step 1/3: Running Recon Agent...")
        scan_results = recon_agent.scan_url(target_url)
        
        # STEP 2: Exploit Agent - Simulate attacks
        print("[INFO] Step 2/3: Running Exploit Agent...")
        exploit_results = exploit_agent.simulate_attack(scan_results)
        
        # STEP 3: Defense Agent - Generate fix suggestions
        print("[INFO] Step 3/3: Running Defense Agent...")
        defense_results = defense_agent.suggest_fixes(exploit_results)
        
        # Combine all results
        final_report = {
            'status': 'success',
            'target_url': target_url,
            'timestamp': scan_results.get('timestamp'),
            'scan': scan_results,
            'exploits': exploit_results,
            'defense': defense_results
        }
        
        print("[INFO] Analysis completed successfully!")
        return jsonify(final_report), 200
        
    except Exception as e:
        print(f"[ERROR] {str(e)}")
        return jsonify({
            'status': 'error',
            'message': f'Analysis failed: {str(e)}'
        }), 500


# Route 3: Get OWASP Top 10 Info
@app.route('/owasp-info', methods=['GET'])
def owasp_info():
    """
    Returns information about OWASP Top 10 vulnerabilities
    """
    owasp_top_10 = [
        "Broken Access Control",
        "Cryptographic Failures",
        "Injection",
        "Insecure Design",
        "Security Misconfiguration",
        "Vulnerable and Outdated Components",
        "Identification and Authentication Failures",
        "Software and Data Integrity Failures",
        "Security Logging and Monitoring Failures",
        "Server-Side Request Forgery (SSRF)"
    ]
    
    return jsonify({
        'status': 'success',
        'owasp_top_10': owasp_top_10
    }), 200


# Run the Flask app
if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug_mode = os.getenv('FLASK_DEBUG', 'True') == 'True'
    
    print(f"🚀 Starting AI Hacker Simulator API on port {port}")
    print(f"📝 Debug mode: {debug_mode}")
    
    app.run(
        host='0.0.0.0',  # Allow external connections
        port=port,
        debug=debug_mode
    )
