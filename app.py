import os
import logging
from datetime import datetime, timedelta
from flask import Flask, render_template, jsonify, request
from werkzeug.middleware.proxy_fix import ProxyFix
from functools import wraps
import time

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "fallback_secret_key_for_dev")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)
 
# Simple rate limiting storage
rate_limit_storage = {}

def rate_limit(max_requests=100, window=3600):
    """Simple rate limiting decorator"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            client_ip = request.environ.get('HTTP_X_FORWARDED_FOR', request.environ.get('REMOTE_ADDR', 'unknown'))
            current_time = time.time()
            
            # Clean old entries
            rate_limit_storage[client_ip] = [
                req_time for req_time in rate_limit_storage.get(client_ip, [])
                if current_time - req_time < window
            ]
            
            # Check rate limit
            if len(rate_limit_storage.get(client_ip, [])) >= max_requests:
                return jsonify({
                    "error": "Rate limit exceeded",
                    "message": f"Maximum {max_requests} requests per hour allowed"
                }), 429
            
            # Add current request
            if client_ip not in rate_limit_storage:
                rate_limit_storage[client_ip] = []
            rate_limit_storage[client_ip].append(current_time)
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# Import routes after app creation
from api.routes import *
from api.ai_endpoints import *

@app.route('/')
def index():
    """Main API documentation page"""
    return render_template('index.html')

@app.route('/docs')
def docs():
    """Detailed API documentation"""
    return render_template('docs.html')

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors with JSON response for API calls"""
    if request.path.startswith('/api/'):
        return jsonify({
            "error": "Endpoint not found",
            "message": "The requested API endpoint does not exist",
            "available_endpoints": [
                "/api/services",
                "/api/services/travel",
                "/api/services/construction",
                "/api/locations",
                "/api/company",
                "/api/contact",
                "/api/pricing",
                "/api/ai/query",
                "/api/ai/suggestions",
                "/api/health"
            ]
        }), 404
    return render_template('docs.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        "error": "Internal server error",
        "message": "An unexpected error occurred. Please try again later."
    }), 500
