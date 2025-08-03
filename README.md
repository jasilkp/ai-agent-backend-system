# AI Agent Backend System for Facebook Content Management

A comprehensive Flask backend system that simulates an AI social media manager for businesses. The system can analyze business websites, generate industry-relevant content, and manage Facebook page posts.

## Features

### 1. Business Understanding API
- Analyzes business websites to extract key information
- Identifies industry, services, and tone of voice
- Creates structured business profiles

### 2. Industry News Analyzer API
- Fetches current industry news and trends
- Provides relevant insights for content generation
- Supports multiple industries (fitness, beauty, food, retail, healthcare)

### 3. Content Generator API
- Generates ready-to-publish social media posts
- Supports multiple content types (promotional, tips, updates)
- Adapts tone based on business profile (professional, friendly, witty)

### 4. Weekly Planner API
- Creates weekly posting schedules
- Supports custom frequency and preferred days
- Maps content to specific days

### 5. Preview & Edit API
- Retrieve all scheduled posts for a week
- Update post content before publishing
- Delete scheduled posts

### 6. Facebook Integration
- Simulate Facebook page connection
- Publish posts to connected Facebook pages
- Complete testing flow from analysis to publishing

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd backend_agent
   ```

2. **Activate virtual environment (if using one)**
   ```bash
   # Windows
   agent\Scripts\activate
   
   # Linux/Mac
   source agent/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

The server will start on `http://localhost:5000`

## API Documentation

### Base URL
```
http://localhost:5000/api
```

### 1. Business Understanding API

**Endpoint:** `POST /api/business/analyze`

**Request Body:**
```json
{
  "website_url": "https://example.com"
}
```

**Response:**
```json
{
  "success": true,
  "business_profile": {
    "id": "business_1",
    "name": "Example Business",
    "industry": "fitness",
    "services": ["Personal Training", "Group Classes", "Nutrition Coaching"],
    "tone_of_voice": "energetic",
    "website_url": "https://example.com"
  }
}
```

### 2. Industry News Analyzer API

**Endpoint:** `POST /api/news/industry`

**Request Body:**
```json
{
  "industry": "fitness"
}
```

**Response:**
```json
{
  "success": true,
  "industry": "fitness",
  "news": [
    "New Study Shows Benefits of Morning Workouts",
    "Fitness Industry Sees 15% Growth in Q3",
    "Popular Fitness Trends for 2024"
  ]
}
```

### 3. Content Generator API

**Endpoint:** `POST /api/content/generate`

**Request Body:**
```json
{
  "business_profile": {
    "name": "FitLife Gym",
    "industry": "fitness",
    "services": ["Personal Training", "Group Classes"],
    "tone_of_voice": "energetic"
  },
  "industry_news": [
    "New Study Shows Benefits of Morning Workouts"
  ],
  "preferences": {
    "tone": "energetic",
    "post_type": "tip",
    "frequency": 3
  }
}
```

**Response:**
```json
{
  "success": true,
  "posts": [
    {
      "id": "post_1",
      "content": "Hey friends! 💡 Here's a little tip we love: Consistency is key to achieving your goals. Hope this helps! - FitLife Gym",
      "type": "tip",
      "tone": "energetic",
      "business_id": "business_1"
    }
  ]
}
```

### 4. Weekly Planner API

**Endpoint:** `POST /api/planner/weekly`

**Request Body:**
```json
{
  "posts": [
    {
      "id": "post_1",
      "content": "Post content here",
      "type": "tip"
    }
  ],
  "frequency": 3,
  "preferred_days": ["Monday", "Wednesday", "Friday"]
}
```

**Response:**
```json
{
  "success": true,
  "schedule": {
    "Monday": {
      "post": {
        "id": "post_1",
        "content": "Post content here"
      },
      "scheduled_date": "2024-01-15",
      "time": "10:00 AM"
    }
  }
}
```

### 5. Preview & Edit API

#### Get Scheduled Posts
**Endpoint:** `GET /api/posts?week_start=2024-01-15`

**Response:**
```json
{
  "success": true,
  "posts": [
    {
      "id": "post_1",
      "business_id": "business_1",
      "content": "Post content",
      "post_type": "tip",
      "scheduled_date": "2024-01-15",
      "status": "draft"
    }
  ]
}
```

#### Update Post
**Endpoint:** `PUT /api/posts/post_1`

**Request Body:**
```json
{
  "content": "Updated post content",
  "post_type": "promo",
  "scheduled_date": "2024-01-16"
}
```

#### Delete Post
**Endpoint:** `DELETE /api/posts/post_1`

### 6. Facebook Integration

#### Connect Facebook Page
**Endpoint:** `POST /api/facebook/connect`

**Request Body:**
```json
{
  "page_name": "My Business Page",
  "page_id": "123456789"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Facebook page connected successfully",
  "page_info": {
    "page_name": "My Business Page",
    "page_id": "123456789",
    "access_token": "mock_token_123456789_1234",
    "status": "connected",
    "connected_at": "2024-01-15T10:00:00"
  }
}
```

#### Publish to Facebook
**Endpoint:** `POST /api/facebook/publish`

**Request Body:**
```json
{
  "content": "Post content to publish",
  "page_id": "123456789"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Post published successfully to Facebook",
  "facebook_response": {
    "id": "fb_post_12345",
    "message": "Post content to publish",
    "created_time": "2024-01-15T10:00:00",
    "permalink_url": "https://facebook.com/fb_post_12345",
    "status": "published"
  }
}
```

### 7. Complete Flow Test

**Endpoint:** `POST /api/test/complete-flow`

**Request Body:**
```json
{
  "website_url": "https://example.com",
  "page_name": "Test Business Page"
}
```

**Response:**
```json
{
  "success": true,
  "flow_completed": true,
  "business_profile": { ... },
  "industry_news": [ ... ],
  "generated_posts": [ ... ],
  "weekly_schedule": { ... },
  "facebook_page": { ... },
  "published_post": { ... }
}
```

### 8. Health Check

**Endpoint:** `GET /api/health`

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:00:00",
  "version": "1.0.0"
}
```

## Testing with Postman

### Postman Collection

Create a new collection in Postman and add the following requests:

1. **Business Analysis**
   - Method: POST
   - URL: `http://localhost:5000/api/business/analyze`
   - Body: `{"website_url": "https://example.com"}`

2. **Industry News**
   - Method: POST
   - URL: `http://localhost:5000/api/news/industry`
   - Body: `{"industry": "fitness"}`

3. **Generate Content**
   - Method: POST
   - URL: `http://localhost:5000/api/content/generate`
   - Body: (Use response from Business Analysis + Industry News)

4. **Weekly Planner**
   - Method: POST
   - URL: `http://localhost:5000/api/planner/weekly`
   - Body: (Use posts from Generate Content)

5. **Connect Facebook**
   - Method: POST
   - URL: `http://localhost:5000/api/facebook/connect`
   - Body: `{"page_name": "Test Page", "page_id": "123"}`

6. **Publish to Facebook**
   - Method: POST
   - URL: `http://localhost:5000/api/facebook/publish`
   - Body: `{"content": "Test post", "page_id": "123"}`

7. **Complete Flow Test**
   - Method: POST
   - URL: `http://localhost:5000/api/test/complete-flow`
   - Body: `{"website_url": "https://example.com", "page_name": "Test Page"}`

## Environment Configuration

The application uses in-memory storage for demo purposes. For production:

1. Add environment variables for configuration
2. Implement proper database storage
3. Add authentication and authorization
4. Configure real Facebook API credentials

## File Structure

```
backend_agent/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This documentation
└── agent/                # Virtual environment
```

## Validation Criteria

To test if the system works correctly:

1. **Start the server:** `python app.py`
2. **Test business analysis:** Use a real business website URL
3. **Verify content generation:** Check that posts match business tone and industry
4. **Test Facebook integration:** Verify mock publishing works
5. **Check complete flow:** Use the `/api/test/complete-flow` endpoint

## Error Handling

The API includes comprehensive error handling:

- 400: Bad Request (missing required fields)
- 404: Not Found (resources not found)
- 500: Internal Server Error (server issues)

All error responses include descriptive messages to help with debugging.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational and demonstration purposes.

## Support

For questions or issues, please contact: info@growthzi.com 