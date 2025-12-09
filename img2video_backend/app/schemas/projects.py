from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime

from .scenes import Scene


class ProjectSettings(BaseModel):
    resolution: str = Field(default="1080p")
    aspectRatio: str = Field(default="16:9")
    voiceId: str = Field(default="zh-CN-XiaoxiaoNeural")
    bgmUrl: Optional[str] = Field(default=None)
    bgmVolume: float = Field(default=0.4, ge=0.0, le=1.0)


class ProjectBase(BaseModel):
    name: str = Field(default="我的新视频")
    settings: ProjectSettings = Field(default_factory=ProjectSettings)


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    settings: Optional[ProjectSettings] = None


class Project(ProjectBase):
    id: str
    scenes: List[Scene] = Field(default_factory=list)
    createdAt: int
    updatedAt: int

    class Config:
        from_attributes = True


class ProjectExportRequest(BaseModel):
    format: str = Field(default="mp4")
    resolution: str = Field(default="1080p")
    includeBgm: bool = Field(default=True)


class ProjectExportResponse(BaseModel):
    taskId: str
