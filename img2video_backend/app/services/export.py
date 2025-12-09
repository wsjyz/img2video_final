from typing import Dict, Optional
from app.schemas import ExportTask, ExportTaskStatus
from app.core.config import settings


class ExportService:
    """Export task management business logic"""
    
    def __init__(self):
        self._tasks: Dict[str, ExportTask] = {}
    
    def create_export_task(self, project_id: str, format: str = "mp4", 
                          resolution: str = "1080p", includeBgm: bool = True) -> ExportTask:
        """Create a new export task"""
        import uuid
        from datetime import datetime
        
        task_id = f"export-{uuid.uuid4().hex[:8]}"
        now = int(datetime.now().timestamp())
        
        task = ExportTask(
            id=task_id,
            projectId=project_id,
            format=format,
            resolution=resolution,
            includeBgm=includeBgm,
            status=ExportTaskStatus.QUEUED,
            progress=0,
            videoUrl=None,
            error=None,
            createdAt=now,
            updatedAt=now
        )
        
        self._tasks[task_id] = task
        
        # TODO: Start background task for export
        
        return task
    
    def get_export_task(self, task_id: str) -> Optional[ExportTask]:
        """Get export task by ID"""
        return self._tasks.get(task_id)
    
    def update_export_task(self, task_id: str, **kwargs) -> Optional[ExportTask]:
        """Update export task status or progress"""
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        from datetime import datetime
        now = int(datetime.now().timestamp())
        
        # Update fields
        for key, value in kwargs.items():
            if hasattr(task, key):
                setattr(task, key, value)
        
        task.updatedAt = now
        self._tasks[task_id] = task
        
        return task
    
    def start_export(self, task_id: str) -> Optional[ExportTask]:
        """Start export task"""
        return self.update_export_task(task_id, 
                                      status=ExportTaskStatus.PROCESSING,
                                      progress=10)
    
    def complete_export(self, task_id: str, video_url: str) -> Optional[ExportTask]:
        """Complete export task successfully"""
        return self.update_export_task(task_id,
                                      status=ExportTaskStatus.FINISHED,
                                      progress=100,
                                      videoUrl=video_url)
    
    def fail_export(self, task_id: str, error: str) -> Optional[ExportTask]:
        """Mark export task as failed"""
        return self.update_export_task(task_id,
                                      status=ExportTaskStatus.FAILED,
                                      progress=0,
                                      error=error)
    
    def export_project_to_video(self, project_id: str, task_id: str) -> str:
        """Export project to video file"""
        # TODO: Implement real MoviePy export logic
        # For now, return a mock URL
        import uuid
        video_id = uuid.uuid4().hex[:8]
        return f"https://example.com/exports/{project_id}/{video_id}.mp4"


# Create a global service instance
export_service = ExportService()
