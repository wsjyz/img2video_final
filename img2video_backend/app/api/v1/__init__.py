from fastapi import APIRouter
from . import projects, scenes, media, export

api_router = APIRouter()

# Include all routers
api_router.include_router(projects.router, prefix="/projects", tags=["projects"])
api_router.include_router(scenes.router, prefix="", tags=["scenes"])  # No prefix, scenes have full path
api_router.include_router(media.router, prefix="/media", tags=["media"])
api_router.include_router(export.router, prefix="/export", tags=["export"])
