from typing import Optional
from fastapi import APIRouter, HTTPException, Query

from app.schemas import (
    Project, ProjectCreate, ProjectSettings,
    ProjectExportRequest, ProjectExportResponse
)
from app.services.projects import project_service
from app.core.responses import ErrorCodes, StandardResponse

router = APIRouter()


@router.post("/", response_model=StandardResponse[Project])
def create_project(
    project: ProjectCreate
):
    """Create a new project"""
    created_project = project_service.create_project(project)
    return StandardResponse(data=created_project)


@router.get("/{project_id}", response_model=StandardResponse[Project])
def get_project(
    project_id: str,
    withScenes: bool = Query(default=True)
):
    """Get project details"""
    project = project_service.get_project(project_id, with_scenes=withScenes)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return StandardResponse(data=project)


@router.put("/{project_id}/settings", response_model=StandardResponse[Project])
def update_project_settings(
    project_id: str,
    settings: ProjectSettings
):
    """Update project settings"""
    project = project_service.update_project_settings(project_id, settings)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return StandardResponse(data=project)


@router.post("/{project_id}/export", response_model=StandardResponse[ProjectExportResponse])
def export_project(
    project_id: str,
    export_request: ProjectExportRequest
):
    """Trigger project export"""
    response = project_service.export_project(project_id, export_request)
    return StandardResponse(data=response, message="queued")
