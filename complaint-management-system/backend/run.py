"""
Production-ready Flask application runner
"""

from app import app
import os

if __name__ == '__main__':
    # Get port from environment variable or use 5000
    port = int(os.environ.get('PORT', 5000))
    
    # Get debug mode from environment
    debug = os.environ.get('FLASK_DEBUG', 'True') == 'True'
    
    # Run the application
    app.run(
        host='0.0.0.0',  # Allow external connections
        port=port,
        debug=debug
    )