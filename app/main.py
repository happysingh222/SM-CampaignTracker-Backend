from fastapi import FastAPI
from app.routes import campaigns, posts, expenses, dashboard
from app.database import close_db_pool
import atexit

app = FastAPI(
    title="Social Media Campaign Management API",
    description="API for managing social media campaigns, posts, and expenses",
    version="1.0.0"
)

# Include routers
app.include_router(campaigns.router)
app.include_router(posts.router)
app.include_router(expenses.router)
app.include_router(dashboard.router)


@app.get("/")
async def root():
    return {
        "message": "Social Media Campaign Management API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.on_event("shutdown")
async def shutdown_event():
    """Close database pool on shutdown"""
    from app.database import close_db_pool
    close_db_pool()


# Register cleanup function
atexit.register(lambda: None)  # Placeholder for sync cleanup if needed

