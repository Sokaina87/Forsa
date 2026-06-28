################################################################################
#  PROJECT        : Forsa Platform API                                         #
#                                                                              #
#  FILE           : config.py                                                  #
#                                                                              #
#  AUTHOR         : By Sokaina ER-RAMI                                         #
#                                                                              #
#  CREATED        : 2026-06-28                                                 #
#                                                                              #
################################################################################


import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    
    # MySQL database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'mysql+pymysql://root:password@localhost:3306/opportunity_db'
    )
    
    # Disable modification tracking to improve performance
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Secret key for sessions, JWT tokens, and CSRF protection
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-2026')
    
    # Debug mode - enables detailed error pages and auto-reload
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    
    @staticmethod
    def init_app(app):
        
        pass


class DevelopmentConfig(Config):
    
    DEBUG = True


class ProductionConfig(Config):
    
    DEBUG = False


class TestingConfig(Config):
    
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:password@localhost:3306/opportunity_test_db'


# Dictionary mapping environment names to configuration classes
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}