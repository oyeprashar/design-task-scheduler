
from fastapi import Request

def getTaskScheduler(request: Request):
    return request.app.state.taskScheduler