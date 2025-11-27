"""
Configuration file for Flask application
"""

class Config:
    # Flask Configuration
    SECRET_KEY = 'your-secret-key-change-this-in-production'
    DEBUG = True
    
    # Database Configuration
    DB_CONFIG = {
        'host': 'localhost',
        'database': 'complaint_db',
        'user': 'root',
        'password': 'your_password',  # CHANGE THIS!
        'port': 3306
    }
    
    # CORS Configuration
    CORS_HEADERS = 'Content-Type'
    
    # API Configuration
    API_PREFIX = '/api'
    
    # Security
    PASSWORD_HASH_ALGORITHM = 'sha256'
    
    # Pagination
    COMPLAINTS_PER_PAGE = 20
    
    # Status Options
    COMPLAINT_STATUSES = ['Pending', 'In Progress', 'Resolved']
    
    # Categories
    COMPLAINT_CATEGORIES = [
        'Academic',
        'Infrastructure',
        'Hostel',
        'Transport',
        'Library',
        'Other'
    ]

class DevelopmentConfig(Config):
    DEBUG = True
    
class ProductionConfig(Config):
    DEBUG = False
    # Use environment variables in production
    # SECRET_KEY = os.environ.get('SECRET_KEY')