from typing import Optional
from app.schemas import (
    ImageGenerateRequest, ImageGenerateResponse,
    ScriptGenerateRequest, ScriptGenerateResponse,
    AudioGenerateRequest, AudioGenerateResponse
)
from app.core.ai_clients import get_ai_client
from app.storage.repo import project_repo
from app.core.responses import ErrorCodes


class MediaService:
    """Media generation business logic"""
    
    def __init__(self):
        self._ai_client = get_ai_client()
    
    def generate_image(self, request: ImageGenerateRequest) -> Optional[ImageGenerateResponse]:
        """Generate image from text prompt"""
        try:
            # Call AI client to generate image
            result = self._ai_client.generate_image(request.prompt, request.sceneId)
            
            # Update scene with generated image
            # First, find the scene and its project
            project = None
            scene = None
            for proj_id, proj in project_repo._projects.items():
                for scn in proj.scenes:
                    if scn.id == request.sceneId:
                        project = proj
                        scene = scn
                        break
                if scene:
                    break
            
            if scene and project:
                # Update scene with image URL and prompt
                project_repo.update_scene(project.id, scene.id, {
                    "imageUrl": result["imageUrl"],
                    "imagePrompt": request.prompt
                })
            
            return ImageGenerateResponse(**result)
        except Exception as e:
            print(f"Failed to generate image: {e}")
            return None
    
    def generate_script(self, request: ScriptGenerateRequest) -> Optional[ScriptGenerateResponse]:
        """Generate script from image"""
        try:
            # Call AI client to generate script
            result = self._ai_client.generate_script(request.imageUrl, request.sceneId)
            
            # Update scene with generated script
            # First, find the scene and its project
            project = None
            scene = None
            for proj_id, proj in project_repo._projects.items():
                for scn in proj.scenes:
                    if scn.id == request.sceneId:
                        project = proj
                        scene = scn
                        break
                if scene:
                    break
            
            if scene and project:
                # Update scene with script text
                project_repo.update_scene(project.id, scene.id, {
                    "text": result["text"]
                })
            
            return ScriptGenerateResponse(**result)
        except Exception as e:
            print(f"Failed to generate script: {e}")
            return None
    
    def generate_audio(self, request: AudioGenerateRequest) -> Optional[AudioGenerateResponse]:
        """Generate audio from text"""
        try:
            # Call AI client to generate audio
            result = self._ai_client.generate_audio(
                request.text, request.voiceId, request.sceneId
            )
            
            # Update scene with generated audio, duration, and subtitles
            # First, find the scene and its project
            project = None
            scene = None
            for proj_id, proj in project_repo._projects.items():
                for scn in proj.scenes:
                    if scn.id == request.sceneId:
                        project = proj
                        scene = scn
                        break
                if scene:
                    break
            
            if scene and project:
                # Update scene with audio URL, duration, and subtitles
                project_repo.update_scene(project.id, scene.id, {
                    "audioUrl": result["audioUrl"],
                    "duration": result["duration"],
                    "subtitles": result["subtitles"]
                })
            
            return AudioGenerateResponse(**result)
        except Exception as e:
            print(f"Failed to generate audio: {e}")
            return None
    
    def upload_media(self, file_data: bytes, filename: str, project_id: str, scene_id: str) -> str:
        """Upload media file"""
        # Use file_store to save the uploaded file
        from app.storage.file_store import file_store
        import uuid
        
        # Generate a unique filename if needed
        if not filename:
            filename = f"upload-{uuid.uuid4().hex[:8]}.jpg"
        
        # Determine file type and save appropriately
        if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
            url = file_store.save_image(project_id, scene_id, file_data, filename)
        elif filename.lower().endswith(('.mp3', '.wav', '.ogg')):
            url = file_store.save_audio(project_id, scene_id, file_data, filename)
        else:
            # For other file types, save as generic file
            from pathlib import Path
            file_path = file_store.get_scene_media_path(project_id, scene_id) / filename
            with open(file_path, "wb") as f:
                f.write(file_data)
            url = file_store._get_file_url(file_path)
        
        # Update the scene with the uploaded media URL if it's an image
        if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
            from app.storage.repo import project_repo
            project_repo.update_scene(project_id, scene_id, {
                "imageUrl": url
            })
        
        return url


# Create a global service instance
media_service = MediaService()
