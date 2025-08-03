"""
PythonAnywhere Deployment Configuration
=====================================

This file contains specific configuration for PythonAnywhere deployment.
It should be used as a reference for setting up your web app on PythonAnywhere.

Deployment Steps:
1. Upload your project to PythonAnywhere Files tab
2. Extract the zip file in the console
3. Create virtual environment: python3 -m venv venv
4. Activate virtual environment: source venv/bin/activate
5. Install dependencies: pip install -r requirements.txt
6. Configure web app in PythonAnywhere dashboard
7. Set WSGI file path to your wsgi.py
8. Reload the web app

Configuration Settings:
- Source code: /home/yourusername/yourprojectname
- Working directory: /home/yourusername/yourprojectname
- WSGI file: /var/www/yourusername_pythonanywhere_com_wsgi.py
"""

# PythonAnywhere specific settings
PYTHONANYWHERE_SETTINGS = {
    'username': 'yourusername',  # Replace with your actual username
    'project_name': 'yourprojectname',  # Replace with your project name
    'domain': 'yourusername.pythonanywhere.com',  # Replace with your domain
    
    # File paths
    'project_path': '/home/yourusername/yourprojectname',
    'venv_path': '/home/yourusername/yourprojectname/venv',
    'wsgi_path': '/var/www/yourusername_pythonanywhere_com_wsgi.py',
    
    # Web app settings
    'python_version': '3.9',
    'source_code': '/home/yourusername/yourprojectname',
    'working_directory': '/home/yourusername/yourprojectname',
    
    # Static files configuration
    'static_files': [
        {
            'url': '/static/',
            'directory': '/home/yourusername/yourprojectname/static/'
        }
    ],
    
    # Environment variables
    'environment_variables': {
        'FLASK_ENV': 'production',
        'SECRET_KEY': 'your-secret-key-here',  # Change this!
        'DEBUG': 'False'
    }
}

# WSGI configuration template
WSGI_TEMPLATE = '''
import sys
import os

# Add your project directory to Python path
path = '/home/yourusername/yourprojectname'
if path not in sys.path:
    sys.path.insert(0, path)

# Set environment variables
os.environ['FLASK_ENV'] = 'production'

# Activate virtual environment
activate_this = '/home/yourusername/yourprojectname/venv/bin/activate_this.py'
with open(activate_this) as file_:
    exec(file_.read(), dict(__file__=activate_this))

# Import your Flask app
from app import app as application
'''

# Deployment checklist
DEPLOYMENT_CHECKLIST = [
    "✅ Upload project files to PythonAnywhere",
    "✅ Extract zip file in console",
    "✅ Create virtual environment: python3 -m venv venv",
    "✅ Activate virtual environment: source venv/bin/activate",
    "✅ Install dependencies: pip install -r requirements.txt",
    "✅ Configure web app in PythonAnywhere dashboard",
    "✅ Set source code path to project directory",
    "✅ Set working directory to project directory",
    "✅ Configure WSGI file",
    "✅ Set up static files",
    "✅ Reload web app",
    "✅ Test the application"
]

# Troubleshooting tips
TROUBLESHOOTING_TIPS = [
    "Check error logs in PythonAnywhere Web tab",
    "Verify all dependencies are installed in virtual environment",
    "Ensure WSGI file path is correct",
    "Check that static files are properly configured",
    "Verify environment variables are set correctly",
    "Make sure the Flask app doesn't run in production mode"
]

def get_deployment_info():
    """Get deployment information"""
    return {
        'settings': PYTHONANYWHERE_SETTINGS,
        'checklist': DEPLOYMENT_CHECKLIST,
        'troubleshooting': TROUBLESHOOTING_TIPS,
        'wsgi_template': WSGI_TEMPLATE
    }

if __name__ == '__main__':
    info = get_deployment_info()
    print("PythonAnywhere Deployment Configuration")
    print("=" * 50)
    print("\nSettings:")
    for key, value in info['settings'].items():
        print(f"  {key}: {value}")
    
    print("\nDeployment Checklist:")
    for item in info['checklist']:
        print(f"  {item}")
    
    print("\nTroubleshooting Tips:")
    for tip in info['troubleshooting']:
        print(f"  {tip}") 