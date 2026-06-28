################################################################################
#  PROJECT        : Forsa Platform API                                         #
#                                                                              #
#  FILE           : run.py                                                     #
#                                                                              #
#  AUTHOR         : By Sokaina ER-RAMI                                         #
#                                                                              #
#  CREATED        : 2026-06-28                                                 #
#                                                                              #
################################################################################


import sys
import os

# Add the project root to Python path to ensure imports work correctly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
import os

# Create the application with the appropriate configuration
config_name = os.getenv('FLASK_CONFIG', 'development')
app = create_app(config_name)

if __name__ == '__main__':
    # Get the port from environment variables or use 5000 as default
    port = int(os.getenv('PORT', 5000))
    
    # Run the Flask development server
    app.run(
        host='0.0.0.0',
        port=port,
        debug=app.config['DEBUG']
    )