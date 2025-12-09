from pathlib import Path
from typing import Optional
import uuid

from app.core.config import settings


class FileStore:
    """File storage handler for media files"""
    
    def __init__(self):
        self._media_root: Path = settings.MEDIA_ROOT
        self._export_root: Path = settings.EXPORT_ROOT
    
    def _ensure_dir(self, path: Path):
        """Ensure directory exists"""
        path.mkdir(parents=True, exist_ok=True)
    
    def get_scene_media_path(self, project_id: str, scene_id: str) -> Path:
        """Get media path for a scene"""
        path = self._media_root / project_id / scene_id
        self._ensure_dir(path)
        return path
    
    def save_image(self, project_id: str, scene_id: str, image_data: bytes, filename: str = None) -> str:
        """Save image to storage and return URL"""
        scene_path = self.get_scene_media_path(project_id, scene_id)
        
        if not filename:
            filename = f"image-{uuid.uuid4().hex[:8]}.jpg"
        
        file_path = scene_path / filename
        with open(file_path, "wb") as f:
            f.write(image_data)
        
        return self._get_file_url(file_path)
    
    def save_audio(self, project_id: str, scene_id: str, audio_data: bytes, filename: str = None) -> str:
        """Save audio to storage and return URL"""
        scene_path = self.get_scene_media_path(project_id, scene_id)
        
        if not filename:
            filename = f"audio-{uuid.uuid4().hex[:8]}.mp3"
        
        file_path = scene_path / filename
        with open(file_path, "wb") as f:
            f.write(audio_data)
        
        return self._get_file_url(file_path)
    
    def save_subtitles(self, project_id: str, scene_id: str, subtitles: dict) -> str:
        """Save subtitles to storage and return URL"""
        scene_path = self.get_scene_media_path(project_id, scene_id)
        filename = f"subtitles-{uuid.uuid4().hex[:8]}.json"
        
        file_path = scene_path / filename
        with open(file_path, "w", encoding="utf-8") as f:
            import json
            json.dump(subtitles, f, ensure_ascii=False, indent=2)
        
        return self._get_file_url(file_path)
    
    def save_exported_video(self, project_id: str, video_data: bytes, filename: str = None) -> str:
        """Save exported video to storage and return URL"""
        export_path = self._export_root / project_id
        self._ensure_dir(export_path)
        
        if not filename:
            from datetime import datetime
            filename = f"export-{datetime.now().timestamp()}.mp4"
        
        file_path = export_path / filename
        with open(file_path, "wb") as f:
            f.write(video_data)
        
        return self._get_file_url(file_path)
    
    def _get_file_url(self, file_path: Path) -> str:
        """Generate URL for a file"""
        # For local development, return a relative URL
        # In production, this would be a proper public URL
        relative_path = file_path.relative_to(settings.PROJECT_ROOT)
        return f"/static/{relative_path}"
    
    def get_file_path(self, url: str) -> Optional[Path]:
        """Get file path from URL"""
        if url.startswith("/static/"):
            relative_path = url[8:]  # Remove /static/
            file_path = settings.PROJECT_ROOT / relative_path
            if file_path.exists():
                return file_path
        return None


# Create a global file store instance
file_store = FileStore()
