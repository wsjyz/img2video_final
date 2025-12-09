import asyncio
from typing import Any, Generic, TypeVar
from pydantic import BaseModel
from fastapi import Response as FastAPIResponse
from fastapi.responses import JSONResponse

T = TypeVar('T')


class StandardResponse(BaseModel, Generic[T]):
    code: int = 0
    message: str = "OK"
    data: T | dict = {}


class ErrorCodes:
    SUCCESS = 0
    PARAM_VALIDATION_FAILED = 1001
    PROJECT_NOT_FOUND = 2001
    SCENE_NOT_FOUND = 2002
    AI_SERVICE_FAILED = 3001
    EXPORT_FAILED = 3002
    UNKNOWN_ERROR = 5000


async def standard_response_handler(request, call_next):
    try:
        response = await call_next(request)
        
        # Check if response is already a JSONResponse with standard format
        if isinstance(response, JSONResponse):
            # For JSON responses, we need to read the body to check if it's already standardized
            body = b""
            async for chunk in response.body_iterator:
                body += chunk
            
            # Reset the body iterator for the response
            response.body_iterator = asyncio.Queue()
            await response.body_iterator.put(body)
            
            if body:
                import json
                try:
                    data = json.loads(body)
                    if isinstance(data, dict) and "code" in data:
                        # Already standardized response
                        return response
                except json.JSONDecodeError:
                    pass
            
            # Not standardized, wrap it
            return JSONResponse(
                content=StandardResponse(data=json.loads(body) if body else {}).model_dump()
            )
        
        # For non-JSON responses (like static files, redirects, etc.), return as-is
        return response
    except Exception as e:
        # Handle exceptions and return standard error response
        return JSONResponse(
            status_code=500,
            content=StandardResponse(
                code=ErrorCodes.UNKNOWN_ERROR,
                message=str(e),
                data={}
            ).model_dump()
        )
