from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
import json
import random
from datetime import datetime, timedelta
import re
import os
import logging
from config import get_config

# Configure logging
logging.basicConfig(
    level=get_config().LOG_LEVEL,
    format=get_config().LOG_FORMAT
)
logger = logging.getLogger(__name__)

# Create Flask app with configuration
app = Flask(__name__, static_folder='static')
app.config.from_object(get_config())

# Configure CORS
CORS(app, origins=app.config.get('CORS_ORIGINS', ['*']))

# In-memory storage for demo purposes
business_profiles = {}
scheduled_posts = {}
facebook_pages = {}

class BusinessProfile:
    def __init__(self, name, industry, services, tone_of_voice, website_url):
        self.name = name
        self.industry = industry
        self.services = services
        self.tone_of_voice = tone_of_voice
        self.website_url = website_url

class ScheduledPost:
    def __init__(self, id, business_id, content, post_type, scheduled_date, status="draft"):
        self.id = id
        self.business_id = business_id
        self.content = content
        self.post_type = post_type
        self.scheduled_date = scheduled_date
        self.status = status

# Helper functions
def extract_business_info(url):
    """Extract basic business information from website"""
    try:
        from urllib.parse import urlparse
        parsed = urlparse(url)
        if parsed.scheme not in ('http', 'https') or not parsed.netloc:
            raise ValueError('URL must start with http:// or https://')
        response = requests.get(
            url,
            timeout=app.config.get('WEBSITE_ANALYSIS_TIMEOUT', 10),
            headers={'User-Agent': 'Mozilla/5.0 (compatible; AIAgentBackend/1.0)'}
        )
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract title
        title = soup.find('title')
        business_name = title.get_text().strip() if title else "Unknown Business"
        
        # Try to find business name in various elements
        name_selectors = ['h1', '.business-name', '.company-name', '.brand-name']
        for selector in name_selectors:
            element = soup.select_one(selector)
            if element:
                business_name = element.get_text().strip()
                break
        
        # Determine industry based on keywords with improved detection
        page_text = soup.get_text().lower()
        title_text = soup.find('title').get_text().lower() if soup.find('title') else ""
        
        # Enhanced industry keywords with priority scoring
        industry_keywords = {
            'ecommerce': ['e-commerce', 'online shopping', 'buy online', 'shop online', 'flipkart', 'amazon', 'ebay', 'etsy', 'marketplace', 'digital store', 'online store', 'ecommerce'],
            'fitness': ['gym', 'fitness', 'workout', 'exercise', 'training', 'personal trainer', 'fitness center', 'health club'],
            'beauty': ['salon', 'beauty', 'hair', 'spa', 'cosmetic', 'makeup', 'skincare', 'beauty salon'],
            'food': ['restaurant', 'cafe', 'food', 'dining', 'kitchen', 'menu', 'cuisine', 'dining out'],
            'retail': ['shop', 'store', 'retail', 'boutique', 'clothing', 'fashion', 'apparel', 'shopping'],
            'healthcare': ['medical', 'health', 'doctor', 'clinic', 'pharmacy', 'hospital', 'healthcare', 'medicine'],
            'technology': ['tech', 'software', 'app', 'digital', 'technology', 'it services', 'software development'],
            'education': ['school', 'university', 'college', 'education', 'learning', 'training', 'academy'],
            'automotive': ['car', 'auto', 'automotive', 'dealership', 'vehicle', 'motor', 'automobile']
        }
        
        # Score-based detection
        industry_scores = {}
        all_text = page_text + " " + title_text
        
        for industry, keywords in industry_keywords.items():
            score = 0
            for keyword in keywords:
                if keyword in all_text:
                    score += 1
                    # Give extra weight to title matches
                    if keyword in title_text:
                        score += 2
            if score > 0:
                industry_scores[industry] = score
        
        # Select industry with highest score
        detected_industry = 'general'
        if industry_scores:
            detected_industry = max(industry_scores, key=industry_scores.get)
            
        # Special handling for e-commerce sites
        if detected_industry == 'ecommerce':
            detected_industry = 'retail'  # Map ecommerce to retail for content generation
        
        # Extract services from common elements
        services = []
        service_selectors = ['.services', '.offerings', '.products', '.menu']
        for selector in service_selectors:
            elements = soup.select(selector)
            for element in elements:
                services.extend([item.strip() for item in element.get_text().split('\n') if item.strip()])
        
        if not services:
            services = ["General Services"]
        
        # Determine tone based on industry
        tone_mapping = {
            'fitness': 'energetic',
            'beauty': 'elegant',
            'food': 'warm',
            'retail': 'friendly',
            'healthcare': 'professional',
            'technology': 'professional',
            'education': 'professional',
            'automotive': 'professional',
            'ecommerce': 'friendly'
        }
        tone = tone_mapping.get(detected_industry, 'professional')
        
        return {
            'name': business_name,
            'industry': detected_industry,
            'services': services[:5],  # Limit to 5 services
            'tone_of_voice': tone,
            'website_url': url
        }
    except Exception as e:
        return {
            'name': 'Unknown Business',
            'industry': 'general',
            'services': ['General Services'],
            'tone_of_voice': 'professional',
            'website_url': url
        }

def get_industry_news(industry):
    """Get industry news (mock implementation)"""
    news_templates = {
        'fitness': [
            "New Study Shows Benefits of Morning Workouts",
            "Fitness Industry Sees 15% Growth in Q3",
            "Popular Fitness Trends for 2024",
            "How Technology is Transforming Gym Experiences",
            "Mental Health Benefits of Regular Exercise"
        ],
        'beauty': [
            "Latest Beauty Trends Taking Over Social Media",
            "Sustainable Beauty Products on the Rise",
            "Skincare Routines for Different Skin Types",
            "Professional Salon Services in High Demand",
            "Beauty Industry Adapts to Post-Pandemic Changes"
        ],
        'food': [
            "Local Restaurants Embrace Farm-to-Table Movement",
            "Food Delivery Services See Record Growth",
            "Popular Food Trends for 2024",
            "Cafes Adapt to Remote Work Culture",
            "Sustainable Food Practices Gain Popularity"
        ],
        'retail': [
            "E-commerce Continues to Dominate Retail",
            "Local Businesses Adapt to Digital Transformation",
            "Sustainable Shopping Trends on the Rise",
            "Retail Technology Innovations in 2024",
            "Customer Experience Becomes Key Differentiator"
        ],
        'healthcare': [
            "Telemedicine Adoption Accelerates",
            "Mental Health Awareness Increases",
            "Preventive Care Gains Importance",
            "Healthcare Technology Innovations",
            "Patient-Centric Care Models Emerge"
        ],
        'technology': [
            "AI and Machine Learning Transform Business Operations",
            "Cloud Computing Adoption Accelerates",
            "Cybersecurity Becomes Top Priority for Businesses",
            "Digital Transformation Trends in 2024",
            "Remote Work Technology Solutions in Demand"
        ],
        'education': [
            "Online Learning Platforms See Record Growth",
            "EdTech Innovations Transform Classroom Experience",
            "Professional Development Goes Digital",
            "Skills Training Adapts to New Technologies",
            "Educational Technology Investment Increases"
        ],
        'automotive': [
            "Electric Vehicle Market Continues Rapid Growth",
            "Connected Car Technology Advances",
            "Autonomous Driving Features Gain Popularity",
            "Sustainable Automotive Solutions Emerge",
            "Digital Car Buying Experience Evolves"
        ]
    }
    
    return news_templates.get(industry, [
        "Industry Trends and Insights",
        "Business Growth Strategies",
        "Customer Engagement Best Practices",
        "Digital Transformation in Business",
        "Innovation in Various Industries"
    ])

def generate_content(business_profile, industry_news, preferences):
    """Generate social media content based on business profile and preferences"""
    tone = preferences.get('tone', 'professional')
    post_type = preferences.get('post_type', 'tip')
    frequency = preferences.get('frequency', 3)
    
    content_templates = {
        'promo': {
            'professional': [
                "🎯 Special Offer Alert! {business_name} is excited to announce our latest {service} promotion. Don't miss out on this exclusive opportunity!",
                "💼 Limited Time Deal: Experience the best of {service} at {business_name}. Book your appointment today!",
                "🔥 Exclusive Promotion: {business_name} brings you premium {service} at unbeatable prices. Act fast!"
            ],
            'friendly': [
                "Hey there! 👋 {business_name} has something amazing for you - our {service} special! You're going to love it!",
                "Guess what? 🎉 {business_name} is offering an incredible deal on {service}. We can't wait to see you!",
                "Your friends at {business_name} have a surprise for you! 💝 Check out our {service} promotion!"
            ],
            'witty': [
                "Plot twist: {business_name} just dropped the best {service} deal ever! 🎭 No spoilers, but it's epic!",
                "Breaking news: {business_name} is giving away {service} deals like it's going out of style! 📰",
                "Alert: {business_name} has gone temporarily insane with our {service} prices! 🤪 Don't miss the madness!"
            ]
        },
        'tip': {
            'professional': [
                "💡 Pro Tip: {tip_content} At {business_name}, we're committed to sharing valuable insights with our community.",
                "📚 Industry Insight: {tip_content} Learn more about how {business_name} can help you achieve your goals.",
                "🔍 Expert Advice: {tip_content} Trust {business_name} for professional guidance and solutions."
            ],
            'friendly': [
                "Hey friends! 💡 Here's a little tip we love: {tip_content} Hope this helps! - {business_name}",
                "Quick tip from your pals at {business_name}! 💭 {tip_content} We're here to help!",
                "Sharing is caring! 💝 Here's a helpful tip: {tip_content} From your friends at {business_name}"
            ],
            'witty': [
                "Life hack alert! 🚨 {tip_content} Courtesy of the geniuses at {business_name} 😎",
                "Plot twist: {tip_content} Mind = blown! 🤯 Thanks, {business_name}!",
                "Hot take: {tip_content} You're welcome! 😏 - {business_name}"
            ]
        },
        'update': {
            'professional': [
                "📢 Update: {business_name} is excited to announce {update_content}. Stay tuned for more developments!",
                "🔔 Important Notice: {business_name} has some exciting news: {update_content}",
                "📈 Progress Report: {business_name} is proud to share {update_content} with our valued community."
            ],
            'friendly': [
                "Hey everyone! 👋 {business_name} has some exciting news: {update_content} We're so excited to share this with you!",
                "Big news from your friends at {business_name}! 🎉 {update_content} We can't wait to tell you more!",
                "Guess what? {business_name} has an update: {update_content} We're thrilled to share this journey with you!"
            ],
            'witty': [
                "Breaking news from {business_name}! 📰 {update_content} Plot twist: it's actually good news! 🎭",
                "Alert: {business_name} has gone and done something awesome again! 🚨 {update_content}",
                "Spoiler alert: {business_name} has news! 🎬 {update_content} And yes, it's as cool as it sounds! 😎"
            ]
        }
    }
    
    # Generate content based on type and tone
    templates = content_templates.get(post_type, {}).get(tone, content_templates['tip']['professional'])
    
    # Create content variations
    posts = []
    for i in range(frequency):
        template = random.choice(templates)
        
        # Fill in placeholders
        content = template.format(
            business_name=business_profile['name'],
            service=random.choice(business_profile['services']),
            tip_content=random.choice([
                "Consistency is key to achieving your goals.",
                "Quality over quantity always wins in the long run.",
                "Customer satisfaction should be your top priority.",
                "Innovation keeps your business ahead of the competition.",
                "Building relationships with customers creates lasting success."
            ]),
            update_content=random.choice([
                "new improvements to our services",
                "expanded offerings to better serve our community",
                "enhanced customer experience initiatives",
                "partnerships that will benefit our customers",
                "innovations in our industry approach"
            ])
        )
        
        posts.append({
            'id': f"post_{i+1}",
            'content': content,
            'type': post_type,
            'tone': tone,
            'business_id': business_profile.get('id', 'unknown')
        })
    
    return posts

def create_weekly_schedule(posts, frequency, preferred_days=None):
    """Create a weekly schedule for posts"""
    weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    
    if preferred_days:
        available_days = [day for day in weekdays if day in preferred_days]
    else:
        available_days = weekdays[:5]  # Monday to Friday by default
    
    schedule = {}
    for i, post in enumerate(posts[:frequency]):
        day_index = i % len(available_days)
        day = available_days[day_index]
        
        # Calculate next occurrence of this day
        today = datetime.now()
        days_ahead = weekdays.index(day) - today.weekday()
        if days_ahead <= 0:
            days_ahead += 7
        
        scheduled_date = today + timedelta(days=days_ahead)
        
        schedule[day] = {
            'post': post,
            'scheduled_date': scheduled_date.strftime('%Y-%m-%d'),
            'time': '10:00 AM'  # Default time
        }
    
    return schedule

# API Endpoints

@app.route('/api/business/analyze', methods=['POST'])
def analyze_business():
    """Business Understanding API"""
    try:
        data = request.get_json()
        website_url = data.get('website_url')
        
        if not website_url:
            return jsonify({'error': 'Website URL is required'}), 400
        
        # Extract business information
        business_info = extract_business_info(website_url)
        business_id = f"business_{len(business_profiles) + 1}"
        business_info['id'] = business_id
        
        # Store business profile
        business_profiles[business_id] = BusinessProfile(
            business_info['name'],
            business_info['industry'],
            business_info['services'],
            business_info['tone_of_voice'],
            business_info['website_url']
        )
        
        return jsonify({
            'success': True,
            'business_profile': business_info
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/news/industry', methods=['POST'])
def get_industry_news_api():
    """Industry News Analyzer API"""
    try:
        data = request.get_json()
        industry = data.get('industry', 'general')
        
        news = get_industry_news(industry)
        
        return jsonify({
            'success': True,
            'industry': industry,
            'news': news
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/content/generate', methods=['POST'])
def generate_content_api():
    """Content Generator API"""
    try:
        data = request.get_json()
        business_profile = data.get('business_profile', {})
        industry_news = data.get('industry_news', [])
        preferences = data.get('preferences', {})
        
        posts = generate_content(business_profile, industry_news, preferences)
        
        return jsonify({
            'success': True,
            'posts': posts
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/planner/weekly', methods=['POST'])
def create_weekly_planner():
    """Weekly Planner API"""
    try:
        data = request.get_json()
        posts = data.get('posts', [])
        frequency = data.get('frequency', 3)
        preferred_days = data.get('preferred_days', None)
        
        schedule = create_weekly_schedule(posts, frequency, preferred_days)
        
        return jsonify({
            'success': True,
            'schedule': schedule
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts', methods=['GET'])
def get_scheduled_posts():
    """Preview & Edit API - GET all scheduled posts"""
    try:
        week_start = request.args.get('week_start')
        if week_start:
            # Filter posts for specific week
            filtered_posts = {k: v for k, v in scheduled_posts.items() 
                            if v.scheduled_date.startswith(week_start)}
        else:
            filtered_posts = scheduled_posts
        
        posts_data = []
        for post_id, post in filtered_posts.items():
            posts_data.append({
                'id': post.id,
                'business_id': post.business_id,
                'content': post.content,
                'post_type': post.post_type,
                'scheduled_date': post.scheduled_date,
                'status': post.status
            })
        
        return jsonify({
            'success': True,
            'posts': posts_data
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<post_id>', methods=['PUT'])
def update_scheduled_post(post_id):
    """Preview & Edit API - UPDATE post content"""
    try:
        data = request.get_json()
        
        if post_id not in scheduled_posts:
            return jsonify({'error': 'Post not found'}), 404
        
        post = scheduled_posts[post_id]
        post.content = data.get('content', post.content)
        post.post_type = data.get('post_type', post.post_type)
        post.scheduled_date = data.get('scheduled_date', post.scheduled_date)
        
        return jsonify({
            'success': True,
            'message': 'Post updated successfully',
            'post': {
                'id': post.id,
                'business_id': post.business_id,
                'content': post.content,
                'post_type': post.post_type,
                'scheduled_date': post.scheduled_date,
                'status': post.status
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<post_id>', methods=['DELETE'])
def delete_scheduled_post(post_id):
    """Preview & Edit API - DELETE scheduled post"""
    try:
        if post_id not in scheduled_posts:
            return jsonify({'error': 'Post not found'}), 404
        
        del scheduled_posts[post_id]
        
        return jsonify({
            'success': True,
            'message': 'Post deleted successfully'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/facebook/connect', methods=['POST'])
def connect_facebook_page():
    """Facebook Page Connection API"""
    try:
        data = request.get_json()
        page_name = data.get('page_name', 'Test Business Page')
        page_id = data.get('page_id', f"page_{len(facebook_pages) + 1}")
        
        # Simulate Facebook connection
        facebook_pages[page_id] = {
            'page_name': page_name,
            'page_id': page_id,
            'access_token': f"mock_token_{page_id}_{random.randint(1000, 9999)}",
            'status': 'connected',
            'connected_at': datetime.now().isoformat()
        }
        
        return jsonify({
            'success': True,
            'message': 'Facebook page connected successfully',
            'page_info': facebook_pages[page_id]
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/facebook/publish', methods=['POST'])
def publish_to_facebook():
    """Publish post to Facebook"""
    try:
        data = request.get_json()
        post_content = data.get('content')
        page_id = data.get('page_id')
        
        if not post_content or not page_id:
            return jsonify({'error': 'Content and page_id are required'}), 400
        
        if page_id not in facebook_pages:
            return jsonify({'error': 'Facebook page not connected'}), 404
        
        # Simulate Facebook API call
        post_id = f"fb_post_{random.randint(10000, 99999)}"
        
        # Mock Facebook response
        facebook_response = {
            'id': post_id,
            'message': post_content,
            'created_time': datetime.now().isoformat(),
            'permalink_url': f"https://facebook.com/{post_id}",
            'status': 'published'
        }
        
        return jsonify({
            'success': True,
            'message': 'Post published successfully to Facebook',
            'facebook_response': facebook_response
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/test/complete-flow', methods=['POST'])
def test_complete_flow():
    """Test the complete flow from business analysis to Facebook publishing"""
    try:
        data = request.get_json()
        website_url = data.get('website_url')
        page_name = data.get('page_name', 'Test Business Page')
        
        # Step 1: Analyze business
        business_info = extract_business_info(website_url)
        business_id = f"business_{len(business_profiles) + 1}"
        business_info['id'] = business_id
        
        # Step 2: Get industry news
        industry_news = get_industry_news(business_info['industry'])
        
        # Step 3: Generate content
        preferences = {
            'tone': business_info['tone_of_voice'],
            'post_type': 'tip',
            'frequency': 3
        }
        posts = generate_content(business_info, industry_news, preferences)
        
        # Step 4: Create weekly schedule
        schedule = create_weekly_schedule(posts, 3)
        
        # Step 5: Connect Facebook page
        page_id = f"page_{len(facebook_pages) + 1}"
        facebook_pages[page_id] = {
            'page_name': page_name,
            'page_id': page_id,
            'access_token': f"mock_token_{page_id}_{random.randint(1000, 9999)}",
            'status': 'connected',
            'connected_at': datetime.now().isoformat()
        }
        
        # Step 6: Publish first post
        first_post = posts[0]['content']
        post_id = f"fb_post_{random.randint(10000, 99999)}"
        
        facebook_response = {
            'id': post_id,
            'message': first_post,
            'created_time': datetime.now().isoformat(),
            'permalink_url': f"https://facebook.com/{post_id}",
            'status': 'published'
        }
        
        return jsonify({
            'success': True,
            'flow_completed': True,
            'business_profile': business_info,
            'industry_news': industry_news,
            'generated_posts': posts,
            'weekly_schedule': schedule,
            'facebook_page': facebook_pages[page_id],
            'published_post': facebook_response
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

@app.route('/test-frontend', methods=['GET'])
def serve_test_frontend():
    """Serve the test_frontend.html file"""
    try:
        return send_from_directory('static', 'test_frontend.html')
    except FileNotFoundError:
        return jsonify({'error': 'test_frontend.html not found'}), 404

@app.route('/', methods=['GET'])
def home():
    """Redirect to the test frontend"""
    return send_from_directory('static', 'test_frontend.html')

if __name__ == '__main__':
    # Only run the development server if not in production
    if app.config.get('FLASK_ENV') != 'production':
        app.run(
            debug=app.config.get('DEBUG', True),
            host=app.config.get('HOST', '0.0.0.0'),
            port=app.config.get('PORT', 5000)
        )
    else:
        logger.info("Production mode - use WSGI server") 