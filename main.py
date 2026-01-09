"""
Vercel serverless function entry point for FastAPI
Following the same pattern as billyfy project
"""
from app.main import app

# Expose app at module level for Vercel
# Vercel will look for 'app' variable in main.py

# For local development
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)

