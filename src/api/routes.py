from fastapi import APIRouter, HTTPException, Depends

from src.api.dependencies import getTaskScheduler
from src.api.schemas import EnqueueRequest, StatusRequest, QueueConfig
from src.scheduler.task_scheduler import TaskScheduler

router = APIRouter()

@router.post("queue/enqueue", status_code=202)
def enqueue(
    request: EnqueueRequest,
    handler: TaskScheduler = Depends(getTaskScheduler)
):
    return handler.enqueue(request)

@router.post("/queue/regster", status_code=202)
def registerQueue(
    request: QueueConfig,
    handler: TaskScheduler = Depends(getTaskScheduler)
):
    return handler.enqueue(request)


@router.get("/status", status_code=202)
def status(request: StatusRequest):
    try:

        return {
            "status": "dummy",
            "task_id": request.task_id
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))