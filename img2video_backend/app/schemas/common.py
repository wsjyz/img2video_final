from typing import Any, Generic, TypeVar
from pydantic import BaseModel

T = TypeVar('T')


class StandardResponse(BaseModel, Generic[T]):
    code: int = 0
    message: str = "OK"
    data: T | dict = {}
