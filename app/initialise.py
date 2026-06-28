################################################################################
#  PROJECT        : Forsa Platform API                                         #
#                                                                              #
#  FILE           : initialise.py                                              #
#                                                                              #
#  AUTHOR         : By Sokaina ER-RAMI                                         #
#                                                                              #
#  CREATED        : 2026-06-28                                                 #
#                                                                              #
################################################################################


from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from app.config import config
import os

# Initialize extensions (not yet bound to the app)
db = SQLAlchemy()
ma = Marshmallow()


def create_app(config_name='default'):
    
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)
    
    # Initialize extensions with the app
    db.init_app(app)
    ma.init_app(app)
    
    # Create database tables if they don't exist
    with app.app_context():
        db.create_all()
    
    # Import routes after app initialization to avoid circular imports
    from app import routes
    
    return app