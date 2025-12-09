import json
import uuid
from typing import Dict, List, Optional
from datetime import datetime
from pathlib import Path

from app.schemas import Project, Scene
from app.core.config import settings


class ProjectRepository:
    """In-memory + JSON file repository for projects"""
    
    def __init__(self):
        self._projects: Dict[str, Project] = {}
        self._data_file: Path = settings.DATA_ROOT / "projects.json"
        self._load_data()
    
    def _load_data(self):
        """Load projects from JSON file"""
        try:
            if self._data_file.exists():
                with open(self._data_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for project_data in data:
                        project = Project(**project_data)
                        self._projects[project.id] = project
        except Exception as e:
            print(f"Failed to load projects: {e}")
    
    def _save_data(self):
        """Save projects to JSON file"""
        try:
            with open(self._data_file, "w", encoding="utf-8") as f:
                projects_data = [project.model_dump() for project in self._projects.values()]
                json.dump(projects_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Failed to save projects: {e}")
    
    # Project methods
    def create_project(self, project: Project) -> Project:
        project_id = f"proj-{uuid.uuid4().hex[:8]}"
        now = int(datetime.now().timestamp())
        
        new_project = Project(
            id=project_id,
            name=project.name,
            settings=project.settings,
            scenes=[],
            createdAt=now,
            updatedAt=now
        )
        
        self._projects[project_id] = new_project
        self._save_data()
        return new_project
    
    def get_project(self, project_id: str) -> Optional[Project]:
        return self._projects.get(project_id)
    
    def update_project(self, project_id: str, project_update: Dict) -> Optional[Project]:
        project = self._projects.get(project_id)
        if not project:
            return None
        
        # Update project fields
        for key, value in project_update.items():
            if hasattr(project, key):
                setattr(project, key, value)
        
        project.updatedAt = int(datetime.now().timestamp())
        self._save_data()
        return project
    
    def delete_project(self, project_id: str) -> bool:
        if project_id in self._projects:
            del self._projects[project_id]
            self._save_data()
            return True
        return False
    
    # Scene methods
    def create_scene(self, project_id: str, scene: Scene) -> Optional[Scene]:
        project = self._projects.get(project_id)
        if not project:
            return None
        
        scene_id = f"scene-{uuid.uuid4().hex[:8]}"
        now = int(datetime.now().timestamp())
        
        new_scene = Scene(
            id=scene_id,
            text=scene.text,
            imageUrl=scene.imageUrl,
            imagePrompt=scene.imagePrompt,
            audioUrl=scene.audioUrl,
            subtitles=scene.subtitles,
            duration=scene.duration,
            transition=scene.transition,
            createdAt=now,
            updatedAt=now
        )
        
        project.scenes.append(new_scene)
        project.updatedAt = now
        self._save_data()
        return new_scene
    
    def get_scene(self, project_id: str, scene_id: str) -> Optional[Scene]:
        project = self._projects.get(project_id)
        if not project:
            return None
        
        return next((scene for scene in project.scenes if scene.id == scene_id), None)
    
    def update_scene(self, project_id: str, scene_id: str, scene_update: Dict) -> Optional[Scene]:
        project = self._projects.get(project_id)
        if not project:
            return None
        
        for i, scene in enumerate(project.scenes):
            if scene.id == scene_id:
                # Update scene fields
                for key, value in scene_update.items():
                    if hasattr(scene, key):
                        setattr(scene, key, value)
                
                now = int(datetime.now().timestamp())
                scene.updatedAt = now
                project.updatedAt = now
                self._save_data()
                return scene
        
        return None
    
    def delete_scene(self, project_id: str, scene_id: str) -> bool:
        project = self._projects.get(project_id)
        if not project:
            return False
        
        initial_length = len(project.scenes)
        project.scenes = [scene for scene in project.scenes if scene.id != scene_id]
        
        if len(project.scenes) < initial_length:
            project.updatedAt = int(datetime.now().timestamp())
            self._save_data()
            return True
        return False
    
    def reorder_scenes(self, project_id: str, scene_ids: List[str]) -> Optional[Project]:
        project = self._projects.get(project_id)
        if not project:
            return None
        
        # Create a map of scene_id to scene
        scene_map = {scene.id: scene for scene in project.scenes}
        
        # Reorder scenes according to scene_ids
        new_scenes = []
        for scene_id in scene_ids:
            if scene_id in scene_map:
                new_scenes.append(scene_map[scene_id])
        
        # Add any remaining scenes that weren't in scene_ids
        for scene in project.scenes:
            if scene.id not in scene_ids:
                new_scenes.append(scene)
        
        project.scenes = new_scenes
        project.updatedAt = int(datetime.now().timestamp())
        self._save_data()
        return project


# Create a global repository instance
project_repo = ProjectRepository()
