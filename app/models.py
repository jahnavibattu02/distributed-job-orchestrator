
from typing import Any

from pydantic import BaseModel, Field


class TaskRequest(BaseModel): #defines what the user sends.
    task_name: str = Field(min_length=1, max_length=100)
    payload: dict[str, Any]

class TaskResponse(BaseModel): #defines what our application sends back.
    task_id: str
    task_name: str
    status: str
    message: str

class TaskResponse(BaseModel):
    task_id: str
    status: str