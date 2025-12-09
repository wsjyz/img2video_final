from typing import List
from fastapi import APIRouter, HTTPException

from app.schemas import (
    Scene, SceneCreate, SceneUpdate, SceneReorder,
    SceneResponse, StandardResponse
)
from app.services.scenes import scene_service
from app.core.responses import ErrorCodes

router = APIRouter()


@router.post("/projects/{project_id}/scenes", response_model=StandardResponse[Scene])
def create_scene(
    project_id: str,
    scene: SceneCreate
):
    """Create a new scene"""
    created_scene = scene_service.create_scene(project_id, scene)
    if not created_scene:
        raise HTTPException(status_code=404, detail="Project not found")
    return StandardResponse(data=created_scene)


@router.put("/scenes/{scene_id}", response_model=StandardResponse[Scene])
def update_scene(
    scene_id: str,
    scene_update: SceneUpdate
):
    """Update a scene"""
    # Find the scene and its project
    from app.storage.repo import project_repo
    project = None
    for proj in project_repo._projects.values():
        for scn in proj.scenes:
            if scn.id == scene_id:
                project = proj
                break
        if project:
            break
    
    if not project:
        raise HTTPException(status_code=404, detail="Scene not found")
    
    updated_scene = scene_service.update_scene(project.id, scene_id, scene_update)
    if not updated_scene:
        raise HTTPException(status_code=404, detail="Scene not found")
    return StandardResponse(data=updated_scene)


@router.delete("/projects/{project_id}/scenes/{scene_id}", response_model=StandardResponse[dict])
def delete_scene(
    project_id: str,
    scene_id: str
):
    """Delete a scene"""
    success = scene_service.delete_scene(project_id, scene_id)
    if not success:
        raise HTTPException(status_code=404, detail="Scene not found")
    return StandardResponse(message="deleted", data={})


@router.post("/projects/{project_id}/scenes/reorder", response_model=StandardResponse[List[Scene]])
def reorder_scenes(
    project_id: str,
    scene_reorder: SceneReorder
):
    """Reorder scenes"""
    scenes = scene_service.reorder_scenes(project_id, scene_reorder)
    if scenes is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return StandardResponse(data=scenes)
