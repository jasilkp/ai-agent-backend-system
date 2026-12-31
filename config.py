import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration class"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = False
    TESTING = False
    
    # Flask-CORS settings
    CORS_HEADERS = 'Content-Type'
    
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
    
    # API rate limiting (if needed)
    RATELIMIT_ENABLED = True
    RATELIMIT_STORAGE_URL = "memory://"
    
    # Logging configuration
    LOG_LEVEL = 'INFO'
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Static files configuration
    STATIC_FOLDER = 'static'
    STATIC_URL_PATH = '/static'
    
    # Maximum content length for file uploads
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    
    # Request timeout settings
    REQUEST_TIMEOUT = 30
    
    # Facebook API settings (for future use)
    FACEBOOK_APP_ID = os.environ.get('FACEBOOK_APP_ID')
    FACEBOOK_APP_SECRET = os.environ.get('FACEBOOK_APP_SECRET')
    
    # Content generation settings
    MAX_POSTS_PER_REQUEST = 10
    DEFAULT_POST_FREQUENCY = 3
    
    # Business analysis settings
    WEBSITE_ANALYSIS_TIMEOUT = 10
    MAX_SERVICES_EXTRACTED = 5

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    
    # Development-specific settings
    HOST = '0.0.0.0'
    PORT = 5000
    
    # Allow all origins in development
    CORS_ORIGINS = ['*']

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')

    # Production-specific settings
    HOST = '0.0.0.0'
    PORT = int(os.environ.get('PORT', 5000))

    # Read comma-separated CORS origins from env, default to allow all if unset
    _cors_env = os.environ.get('CORS_ORIGINS', '').strip()
    CORS_ORIGINS = [o.strip() for o in _cors_env.split(',') if o.strip()] or ['*']

    # Use environment variable for secret key (set SECRET_KEY in Render dashboard)
    SECRET_KEY = os.environ.get('SECRET_KEY') or Config.SECRET_KEY

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    
    # Test-specific settings
    WTF_CSRF_ENABLED = False

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config():
    """Get configuration based on environment"""
    config_name = os.environ.get('FLASK_ENV', 'development')
    return config.get(config_name, config['default']) 