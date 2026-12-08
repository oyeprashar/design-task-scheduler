from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class EnqueueRequest(BaseModel):
    task_id: str
    queue_id: str
    worker_id: str
    body: dict
    priority: int = 0
    execute_at: float or None = None


@app.post("/enqueue", status_code=202)
def enqueue(request: EnqueueRequest):
    try:
        # Plug in your task enqueuer here

        return {
            "success": True,
            "task_id": request.task_id
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))