from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import campaigns, posts, expenses, dashboard
from app.database import close_db_pool
import atexit

app = FastAPI(
    title="Social Media Campaign Management API",
    description="API for managing social media campaigns, posts, and expenses",
    version="1.0.0"
)

# =========================================================
# CORS CONFIGURATION
# =========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",   # React local
        "http://127.0.0.1:3000",
        "*",                       # Allow all (OK for demo)
    ],
    allow_credentials=True,
    allow_methods=["*"],          # GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],          # Authorization, Content-Type, etc.
)

# =========================================================
# ROUTERS
# =========================================================

app.include_router(campaigns.router)
app.include_router(posts.router)
app.include_router(expenses.router)
app.include_router(dashboard.router)

# =========================================================
# ROOT
# =========================================================

@app.get("/")
async def root():
    return {
        "message": "Social Media Campaign Management API",
        "version": "1.0.0",
        "docs": "/docs"
    }

# =========================================================
# SHUTDOWN EVENT
# =========================================================

@app.on_event("shutdown")
async def shutdown_event():
    """Close database pool on shutdown"""
    close_db_pool()

# Optional sync cleanup hook
atexit.register(lambda: None)
