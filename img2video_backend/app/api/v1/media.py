from fastapi import APIRouter, HTTPException

from app.schemas import (
    ImageGenerateRequest, ImageGenerateResponse,
    ScriptGenerateRequest, ScriptGenerateResponse,
    AudioGenerateRequest, AudioGenerateResponse
)
from app.services.media import media_service
from app.core.responses import ErrorCodes, StandardResponse

router = APIRouter()


@router.post("/generate-image", response_model=StandardResponse[ImageGenerateResponse])
def generate_image(request: ImageGenerateRequest):
    """Generate image from text prompt"""
    result = media_service.generate_image(request)
    if not result:
        raise HTTPException(status_code=500, detail="Failed to generate image")
    return StandardResponse(data=result)


@router.post("/generate-script", response_model=StandardResponse[ScriptGenerateResponse])
def generate_script(request: ScriptGenerateRequest):
    """Generate script from image"""
    result = media_service.generate_script(request)
    if not result:
        raise HTTPException(status_code=500, detail="Failed to generate script")
    return StandardResponse(data=result)


@router.post("/generate-audio", response_model=StandardResponse[AudioGenerateResponse])
def generate_audio(request: AudioGenerateRequest):
    """Generate audio from text"""
    result = media_service.generate_audio(request)
    if not result:
        raise HTTPException(status_code=500, detail="Failed to generate audio")
    return StandardResponse(data=result)


from fastapi import File, UploadFile, Form

@router.post("/upload", response_model=StandardResponse[dict])
async def upload_media(
    project_id: str = Form(...),
    scene_id: str = Form(...),
    file: UploadFile = File(...)
):
    """Upload media file"""
    try:
        # Read file content
        file_content = await file.read()
        
        # Save file using media service with project and scene IDs
        from app.services.media import media_service
        file_url = media_service.upload_media(file_content, file.filename, project_id, scene_id)
        
        return StandardResponse(data={"url": file_url})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
