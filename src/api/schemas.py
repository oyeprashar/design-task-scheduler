"""
BaseModel (Pydantic) = validated data model, not a plain class.
- Validates and coerces types on init (e.g. 123 -> "123"; bad input raises ValidationError)
- Parses dicts/JSON: Model(**data) or Model.model_validate(data)
- Serializes: .model_dump() / .model_dump_json()
- FastAPI uses it to validate request bodies and generate API docs
- Generates __init__, __repr__, __eq__ itself, so no @dataclass needed
- Use `float | None` (not `float or None`) for optional fields
"""

from pydantic import BaseModel, Field
import uuid

class EnqueueRequest(BaseModel):
    task_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    queue_id: str
    worker_id: str
    body: dict
    priority: int = 0
    execute_at: float or None = None


class StatusRequest(BaseModel):
    task_id: str

class QueueConfig(BaseModel):
    queue_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    max_size : int

