from typing import Optional
from pydantic import BaseModel, Field
from enum import Enum


class ExportTaskStatus(str, Enum):
    QUEUED = "queued"
    PROCESSING = "processing"
    FINISHED = "finished"
    FAILED = "failed"


class ExportTaskBase(BaseModel):
    projectId: str
    format: str = Field(default="mp4")
    resolution: str = Field(default="1080p")
    includeBgm: bool = Field(default=True)


class ExportTaskCreate(ExportTaskBase):
    pass


class ExportTask(ExportTaskBase):
    id: str
    status: ExportTaskStatus = Field(default=ExportTaskStatus.QUEUED)
    progress: int = Field(default=0, ge=0, le=100)
    videoUrl: Optional[str] = Field(default=None)
    error: Optional[str] = Field(default=None)
    createdAt: int
    updatedAt: int


class ExportTaskResponse(BaseModel):
    taskId: str
