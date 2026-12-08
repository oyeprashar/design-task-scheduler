"""
Black boxing this to reduce the complexity

Expected behaviour :
    - Either listens to the queue and runs the worker
    - or, runs the worker at a scheduled time like a cron

"""
from abc import ABC, abstractmethod


class WorkerManager(ABC):

    @abstractmethod
    def registerWorker(self):
        pass

    @abstractmethod
    def updateWorkerConfig(self):
        pass

    @abstractmethod
    def unregisterWorker(self):
        pass

    @abstractmethod
    def pauseWorker(self):
        pass


    @abstractmethod
    def executor(self):
        pass




