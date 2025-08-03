#!/usr/bin/env python3
"""
AI Agent Backend System - Startup Script
========================================

This script starts the Flask application for the AI Agent Backend system.
The system provides APIs for business analysis, content generation, and Facebook integration.

Usage:
    python run.py

Features:
- Business website analysis
- Industry news aggregation
- Content generation for social media
- Facebook page integration
- Weekly content planning
"""

import os
import sys
from app import app

def main():
    """Main function to start the Flask application"""
    
    # Configuration
    host = os.environ.get('HOST', '0.0.0.0')
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'True').lower() == 'true'
    
    print("🤖 AI Agent Backend System")
    print("=" * 50)
    print(f"Starting server on http://{host}:{port}")
    print(f"Debug mode: {debug}")
    print("\nAvailable endpoints:")
    print("  GET  /api/health                    - Health check")
    print("  POST /api/business/analyze          - Business analysis")
    print("  POST /api/news/industry             - Industry news")
    print("  POST /api/content/generate          - Content generation")
    print("  POST /api/planner/weekly            - Weekly planning")
    print("  GET  /api/posts                     - Get scheduled posts")
    print("  PUT  /api/posts/<id>                - Update post")
    print("  DELETE /api/posts/<id>              - Delete post")
    print("  POST /api/facebook/connect          - Connect Facebook page")
    print("  POST /api/facebook/publish          - Publish to Facebook")
    print("  POST /api/test/complete-flow        - Test complete flow")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        app.run(
            host=host,
            port=port,
            debug=debug,
            use_reloader=debug
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main() 