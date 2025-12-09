from fastapi import APIRouter, HTTPException

from app.schemas import ExportTask
from app.services.export import export_service
from app.core.responses import ErrorCodes, StandardResponse

router = APIRouter()


@router.get("/{task_id}", response_model=StandardResponse[ExportTask])
def get_export_task(task_id: str):
    """Get export task status"""
    task = export_service.get_export_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Export task not found")
    return StandardResponse(data=task)
