from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.core.config import settings
from app.core.responses import standard_response_handler, StandardResponse
from app.api.v1 import api_router

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Image to Video Backend API"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins in development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Response middleware
@app.middleware("http")
async def response_middleware(request: Request, call_next):
    return await standard_response_handler(request, call_next)

# Static files serving
static_dir = Path(settings.PROJECT_ROOT / "static")
static_dir.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# API v1 router
app.include_router(api_router, prefix=settings.API_V1_STR)

# Health check endpoint
@app.get("/health", response_model=StandardResponse[dict])
def health_check():
    """Health check endpoint"""
    from datetime import datetime
    return StandardResponse(data={
        "status": "healthy",
        "timestamp": int(datetime.now().timestamp())
    })

# Root endpoint
@app.get("/", response_model=StandardResponse[dict])
def root():
    """Root endpoint"""
    return StandardResponse(data={
        "message": "Welcome to img2video_backend API",
        "version": "1.0.0"
    })
