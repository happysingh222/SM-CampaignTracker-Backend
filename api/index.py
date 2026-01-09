"""
Vercel serverless function entry point for FastAPI
"""
import sys
import os

# Get the directory containing this file (api/)
current_dir = os.path.dirname(os.path.abspath(__file__))
# Get the parent directory (project root)
project_root = os.path.dirname(current_dir)

# Debug: Print paths (remove in production if needed)
# print(f"Current dir: {current_dir}")
# print(f"Project root: {project_root}")
# print(f"Python path: {sys.path}")

# Add project root to Python path so we can import app
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Verify app directory exists
app_dir = os.path.join(project_root, "app")
if not os.path.exists(app_dir):
    raise ImportError(f"app directory not found at {app_dir}. Current working directory: {os.getcwd()}")

# Now import the FastAPI app
try:
    from app.main import app
except ImportError as e:
    # Provide more helpful error message
    raise ImportError(
        f"Failed to import app.main. "
        f"Project root: {project_root}, "
        f"App dir exists: {os.path.exists(app_dir)}, "
        f"Python path: {sys.path}, "
        f"Original error: {e}"
    )

# Export the FastAPI app for Vercel
__all__ = ["app"]

