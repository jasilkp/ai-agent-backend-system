#!/usr/bin/env python3
"""
Test script for AI Agent Backend API
====================================

This script tests all the API endpoints to ensure they're working correctly.
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000/api"

def test_health_check():
    """Test the health check endpoint"""
    print("🔍 Testing Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the server is running.")
        return False

def test_business_analysis():
    """Test business analysis endpoint"""
    print("\n🔍 Testing Business Analysis...")
    try:
        data = {"website_url": "https://www.goldsgym.com"}
        response = requests.post(f"{BASE_URL}/business/analyze", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Business analysis successful")
            print(f"   Business: {result['business_profile']['name']}")
            print(f"   Industry: {result['business_profile']['industry']}")
            return result['business_profile']
        else:
            print(f"❌ Business analysis failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Business analysis error: {e}")
        return None

def test_industry_news():
    """Test industry news endpoint"""
    print("\n🔍 Testing Industry News...")
    try:
        data = {"industry": "fitness"}
        response = requests.post(f"{BASE_URL}/news/industry", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Industry news successful")
            print(f"   Found {len(result['news'])} news items")
            return result['news']
        else:
            print(f"❌ Industry news failed: {response.status_code}")
            return []
    except Exception as e:
        print(f"❌ Industry news error: {e}")
        return []

def test_content_generation(business_profile, industry_news):
    """Test content generation endpoint"""
    print("\n🔍 Testing Content Generation...")
    try:
        data = {
            "business_profile": business_profile,
            "industry_news": industry_news,
            "preferences": {
                "tone": "energetic",
                "post_type": "tip",
                "frequency": 3
            }
        }
        response = requests.post(f"{BASE_URL}/content/generate", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Content generation successful")
            print(f"   Generated {len(result['posts'])} posts")
            return result['posts']
        else:
            print(f"❌ Content generation failed: {response.status_code}")
            return []
    except Exception as e:
        print(f"❌ Content generation error: {e}")
        return []

def test_weekly_planner(posts):
    """Test weekly planner endpoint"""
    print("\n🔍 Testing Weekly Planner...")
    try:
        data = {
            "posts": posts,
            "frequency": 3,
            "preferred_days": ["Monday", "Wednesday", "Friday"]
        }
        response = requests.post(f"{BASE_URL}/planner/weekly", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Weekly planner successful")
            print(f"   Scheduled {len(result['schedule'])} posts")
            return result['schedule']
        else:
            print(f"❌ Weekly planner failed: {response.status_code}")
            return {}
    except Exception as e:
        print(f"❌ Weekly planner error: {e}")
        return {}

def test_facebook_connection():
    """Test Facebook connection endpoint"""
    print("\n🔍 Testing Facebook Connection...")
    try:
        data = {
            "page_name": "Test Business Page",
            "page_id": "123456789"
        }
        response = requests.post(f"{BASE_URL}/facebook/connect", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Facebook connection successful")
            print(f"   Page: {result['page_info']['page_name']}")
            return result['page_info']
        else:
            print(f"❌ Facebook connection failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Facebook connection error: {e}")
        return None

def test_facebook_publish(page_info):
    """Test Facebook publishing endpoint"""
    print("\n🔍 Testing Facebook Publishing...")
    try:
        data = {
            "content": "🎉 Exciting news from our team! We're thrilled to share our latest fitness tips and exclusive offers with our amazing community. Stay tuned for more updates! 💪",
            "page_id": page_info['page_id'] if page_info else "123456789"
        }
        response = requests.post(f"{BASE_URL}/facebook/publish", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Facebook publishing successful")
            print(f"   Post ID: {result['facebook_response']['id']}")
            print(f"   URL: {result['facebook_response']['permalink_url']}")
            return result['facebook_response']
        else:
            print(f"❌ Facebook publishing failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Facebook publishing error: {e}")
        return None

def test_complete_flow():
    """Test the complete flow endpoint"""
    print("\n🔍 Testing Complete Flow...")
    try:
        data = {
            "website_url": "https://www.goldsgym.com",
            "page_name": "Test Business Page"
        }
        response = requests.post(f"{BASE_URL}/test/complete-flow", json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Complete flow test successful")
            print(f"   Business: {result['business_profile']['name']}")
            print(f"   Posts generated: {len(result['generated_posts'])}")
            print(f"   Facebook page connected: {result['facebook_page']['page_name']}")
            print(f"   Post published: {result['published_post']['id']}")
            return True
        else:
            print(f"❌ Complete flow test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Complete flow test error: {e}")
        return False

def main():
    """Main test function"""
    print("🤖 AI Agent Backend API Test")
    print("=" * 50)
    
    # Test health check first
    if not test_health_check():
        print("\n❌ Server is not running. Please start the server first.")
        return
    
    # Test individual endpoints
    business_profile = test_business_analysis()
    if business_profile:
        industry_news = test_industry_news()
        posts = test_content_generation(business_profile, industry_news)
        if posts:
            schedule = test_weekly_planner(posts)
        
        page_info = test_facebook_connection()
        if page_info:
            test_facebook_publish(page_info)
    
    # Test complete flow
    test_complete_flow()
    
    print("\n" + "=" * 50)
    print("🎉 API testing completed!")
    print("If all tests passed, your backend is working correctly.")

if __name__ == "__main__":
    main() 