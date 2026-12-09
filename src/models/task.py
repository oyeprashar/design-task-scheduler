import uuid
from pydantic import BaseModel, Field
from typing import Optional

class Task(BaseModel):
    task_id: str
    queue_id: str
    worker_id: str
    body: dict
    priority: int = 0
    execute_at: Optional[float] = None

    def __lt__(self, other):
        return self.priority <= other.priority
