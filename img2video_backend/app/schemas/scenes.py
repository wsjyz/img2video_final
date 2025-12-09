from typing import List, Optional
from pydantic import BaseModel, Field


class SubtitleSegment(BaseModel):
    start: float = Field(ge=0.0)
    end: float = Field(ge=0.0)
    text: str


class SceneBase(BaseModel):
    text: str = Field(default="")
    imageUrl: Optional[str] = Field(default=None)
    imagePrompt: Optional[str] = Field(default=None)
    audioUrl: Optional[str] = Field(default=None)
    subtitles: List[SubtitleSegment] = Field(default_factory=list)
    duration: float = Field(default=3.0, ge=0.0)
    transition: str = Field(default="fade")


class SceneCreate(BaseModel):
    text: str = Field(default="")
    transition: str = Field(default="fade")


class SceneUpdate(BaseModel):
    imageUrl: Optional[str] = None
    text: Optional[str] = None
    transition: Optional[str] = None
    duration: Optional[float] = Field(default=None, ge=0.0)
    subtitles: Optional[List[SubtitleSegment]] = None


class SceneReorder(BaseModel):
    sceneIds: List[str]


class SceneResponse(BaseModel):
    sceneId: str


class Scene(SceneBase):
    id: str
    createdAt: int
    updatedAt: int

    class Config:
        from_attributes = True
