# PythonAnywhere Deployment Guide

This guide will help you deploy your AI Agent Backend Flask application to PythonAnywhere.

## Prerequisites

- PythonAnywhere account (free or paid)
- Your project files uploaded to PythonAnywhere

## Step-by-Step Deployment

### 1. Upload Your Project

1. Go to the **Files** tab in your PythonAnywhere dashboard
2. Upload your project zip file
3. Go to the **Consoles** tab and open a new Bash console
4. Navigate to your home directory and extract the zip file:

```bash
cd ~
unzip your-project-name.zip
cd your-project-name
```

### 2. Set Up Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Web App

1. Go to the **Web** tab in your PythonAnywhere dashboard
2. Click **Add a new web app**
3. Choose **Manual configuration** (not Flask)
4. Select **Python 3.9** (or latest available)
5. Set your **Source code** to: `/home/yourusername/yourprojectname`
6. Set your **Working directory** to: `/home/yourusername/yourprojectname`

### 4. Configure WSGI File

1. In the **Web** tab, click on the **WSGI configuration file** link
2. Replace the content with the following:

```python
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
```

**Important**: Replace `yourusername` and `yourprojectname` with your actual values.

### 5. Configure Static Files

In the **Web** tab, under **Static files**:

- **URL**: `/static/`
- **Directory**: `/home/yourusername/yourprojectname/static/`

### 6. Set Environment Variables

In the **Web** tab, under **Environment variables**:

```
FLASK_ENV=production
SECRET_KEY=your-super-secret-key-here
DEBUG=False
```

### 7. Reload Your Web App

Click the **Reload** button in the **Web** tab.

## Testing Your Deployment

### 1. Health Check

Visit: `https://yourusername.pythonanywhere.com/api/health`

You should see:
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00",
  "version": "1.0.0"
}
```

### 2. Test Frontend

Visit: `https://yourusername.pythonanywhere.com/`

You should see your test frontend page.

### 3. Test API Endpoints

Use the test frontend or Postman to test your API endpoints:

- `POST /api/business/analyze`
- `POST /api/content/generate`
- `POST /api/facebook/connect`
- etc.

## Troubleshooting

### Common Issues

1. **Import Error**: Make sure all dependencies are installed in your virtual environment
2. **Path Error**: Verify the paths in your WSGI file match your actual project structure
3. **Static Files Not Loading**: Check that static files are properly configured
4. **500 Error**: Check the error logs in the **Web** tab

### Error Logs

- **Error log**: Shows application errors
- **Server log**: Shows server-level issues
- **Access log**: Shows incoming requests

### Debugging Steps

1. Check if virtual environment is activated in WSGI file
2. Verify all required files exist
3. Test the application locally first
4. Check Python path configuration
5. Verify environment variables are set correctly

## File Structure

Your deployed project should have this structure:

```
/home/yourusername/yourprojectname/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── wsgi.py               # WSGI configuration
├── requirements.txt       # Python dependencies
├── venv/                 # Virtual environment
├── static/               # Static files
│   └── test_frontend.html
├── deploy.py             # Deployment helper script
├── pythonanywhere_config.py  # PythonAnywhere specific config
└── DEPLOYMENT.md         # This file
```

## Security Considerations

1. **Change the SECRET_KEY**: Use a strong, random secret key
2. **Environment Variables**: Store sensitive data in environment variables
3. **CORS Settings**: Configure CORS properly for production
4. **Debug Mode**: Ensure DEBUG=False in production

## Performance Optimization

1. **Static Files**: Serve static files efficiently
2. **Caching**: Implement appropriate caching strategies
3. **Database**: Consider using a proper database instead of in-memory storage
4. **Monitoring**: Set up logging and monitoring

## Support

If you encounter issues:

1. Check the PythonAnywhere documentation
2. Review the error logs
3. Test locally first
4. Verify all configuration steps

## Next Steps

After successful deployment:

1. Set up a custom domain (if needed)
2. Configure SSL certificates
3. Set up monitoring and logging
4. Implement proper database storage
5. Add authentication and security features 