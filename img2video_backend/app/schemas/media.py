from typing import List, Optional
from pydantic import BaseModel, Field

from .scenes import SubtitleSegment


class ImageGenerateRequest(BaseModel):
    sceneId: str
    prompt: str


class ImageGenerateResponse(BaseModel):
    imageUrl: str


class ScriptGenerateRequest(BaseModel):
    sceneId: str
    imageUrl: str


class ScriptGenerateResponse(BaseModel):
    text: str


class AudioGenerateRequest(BaseModel):
    sceneId: str
    text: str
    voiceId: str


class AudioGenerateResponse(BaseModel):
    audioUrl: str
    duration: float
    subtitles: List[SubtitleSegment]
