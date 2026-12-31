#!/usr/bin/env python3
"""
WSGI Configuration for PythonAnywhere Deployment
===============================================

This file is used by PythonAnywhere to serve the Flask application.
It sets up the environment and imports the Flask app instance.

Usage:
    This file is automatically used by PythonAnywhere's web server.
    No manual execution required.

Configuration:
    - Sets up virtual environment
    - Configures Python path
    - Imports Flask application
    - Handles production environment
"""

import os
import sys

# Add the project directory to Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
if project_dir not in sys.path:
    sys.path.insert(0, project_dir)

# Set environment variables for production
os.environ.setdefault('FLASK_ENV', 'production')

# Activate virtual environment (if exists)
venv_path = os.path.join(project_dir, 'venv', 'bin', 'activate_this.py')
if os.path.exists(venv_path):
    with open(venv_path) as file_:
        exec(file_.read(), dict(__file__=venv_path))

# Import the Flask application
from app import app as application

# For debugging (optional)
if __name__ == "__main__":
    print("WSGI file loaded successfully")
    print(f"Project directory: {project_dir}")
    print(f"Python path: {sys.path}")
    print(f"Flask environment: {os.environ.get('FLASK_ENV', 'not set')}") 