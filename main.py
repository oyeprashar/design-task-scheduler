from fastapi import FastAPI
from src.api.routes import router
from contextlib import asynccontextmanager

from src.scheduler.simple_scheduler import SimpleScheduler

"""
Here we will write the code to initialise the queue


Initialise task scheduler and inject all the dependencies
"""



@asynccontextmanager
async def lifespan(app: FastAPI):

    # queue = InMemoryQueue()
    # scheduler = SimpleScheduler(queue)
    # handler = TaskHandler(scheduler)
    #

    scheduler = SimpleScheduler()
    app.state.taskScheduler = scheduler
    scheduler.start() # the that works in the background

    yield

    scheduler.stop() # the that works in the background

    # Shutdown logic goes here

app = FastAPI(lifespan=lifespan)
app.include_router(router)
