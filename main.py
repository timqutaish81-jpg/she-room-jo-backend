"""
SHE ROOM JO Backend - Main Application Entry Point
FastAPI Server for Automated Data Processing & Airtable Integration
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import routers
from app.routers import webhook, airtable, health

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifecycle management"""
    logger.info("🚀 SHE ROOM JO Backend Starting...")
    yield
    logger.info("🛑 SHE ROOM JO Backend Shutting Down...")

# Initialize FastAPI app
app = FastAPI(
    title=os.getenv("PROJECT_NAME", "SHE ROOM JO Backend"),
    version=os.getenv("PROJECT_VERSION", "1.0.0"),
    description="منصة أتمتة ذكية لإدارة البيانات والعمليات",
    lifespan=lifespan
)

# CORS Middleware Configuration
origins = os.getenv("ALLOWED_ORIGINS", "[]").replace("'", '"')
try:
    import json
    allowed_origins = json.loads(origins)
except:
    allowed_origins = ["http://localhost:3000", "http://localhost:8000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(health.router, prefix="/api/v1/health", tags=["Health"])
app.include_router(webhook.router, prefix="/api/v1/webhooks", tags=["Webhooks"])
app.include_router(airtable.router, prefix="/api/v1/airtable", tags=["Airtable"])

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Global HTTP Exception Handler"""
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "status": "error"}
    )

@app.get("/")
async def root():
    """Root endpoint - API Information"""
    return {
        "message": "مرحباً بك في SHE ROOM JO Backend",
        "version": os.getenv("PROJECT_VERSION", "1.0.0"),
        "status": "active",
        "documentation": "/docs"
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=os.getenv("DEBUG", "True") == "True",
        log_level=os.getenv("LOG_LEVEL", "info").lower()
    )
