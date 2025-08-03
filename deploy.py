#!/usr/bin/env python3
"""
Deployment Script for PythonAnywhere
====================================

This script helps prepare and verify the Flask application for deployment
to PythonAnywhere.

Usage:
    python deploy.py [check|prepare|test]

Commands:
    check    - Verify all required files exist
    prepare  - Prepare the application for deployment
    test     - Test the application locally
"""

import os
import sys
import subprocess
import importlib.util

def check_requirements():
    """Check if all required files exist"""
    required_files = [
        'app.py',
        'config.py',
        'wsgi.py',
        'requirements.txt',
        'static/test_frontend.html'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    
    print("✅ All required files exist")
    return True

def check_dependencies():
    """Check if all dependencies are available"""
    try:
        import flask
        import flask_cors
        import requests
        import bs4
        print("✅ All dependencies are available")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        return False

def test_application():
    """Test the application locally"""
    try:
        # Import the app
        from app import app
        
        # Test basic functionality
        with app.test_client() as client:
            # Test health endpoint
            response = client.get('/api/health')
            if response.status_code == 200:
                print("✅ Health endpoint working")
            else:
                print(f"❌ Health endpoint failed: {response.status_code}")
                return False
            
            # Test static files
            response = client.get('/')
            if response.status_code == 200:
                print("✅ Static files serving correctly")
            else:
                print(f"❌ Static files failed: {response.status_code}")
                return False
        
        print("✅ Application test passed")
        return True
        
    except Exception as e:
        print(f"❌ Application test failed: {e}")
        return False

def prepare_deployment():
    """Prepare the application for deployment"""
    print("🚀 Preparing deployment...")
    
    # Check if virtual environment exists
    if not os.path.exists('venv'):
        print("📦 Creating virtual environment...")
        subprocess.run([sys.executable, '-m', 'venv', 'venv'])
    
    # Install dependencies
    print("📦 Installing dependencies...")
    if os.name == 'nt':  # Windows
        subprocess.run(['venv\\Scripts\\pip', 'install', '-r', 'requirements.txt'])
    else:  # Unix/Linux
        subprocess.run(['venv/bin/pip', 'install', '-r', 'requirements.txt'])
    
    print("✅ Deployment preparation completed")

def main():
    """Main function"""
    if len(sys.argv) < 2:
        print("Usage: python deploy.py [check|prepare|test]")
        return
    
    command = sys.argv[1]
    
    if command == 'check':
        print("🔍 Checking deployment requirements...")
        check_requirements()
        check_dependencies()
        
    elif command == 'prepare':
        print("🚀 Preparing for deployment...")
        if check_requirements():
            prepare_deployment()
        
    elif command == 'test':
        print("🧪 Testing application...")
        if check_requirements() and check_dependencies():
            test_application()
        
    else:
        print(f"❌ Unknown command: {command}")
        print("Available commands: check, prepare, test")

if __name__ == '__main__':
    main() 