from abc import ABC, abstractmethod


class TaskScheduler(ABC):

    @abstractmethod
    def enqueue(self, task):
        pass

    @abstractmethod
    def dequeue(self, type, queueID):
        pass

    @abstractmethod
    def registerQueue(self, queueConfig):
        pass

    @abstractmethod
    def removeQueue(self, queueID):
        pass

    @abstractmethod
    def updateQueueConfig(self):
        pass

    @abstractmethod
    def registerWorker(self):
        pass

    @abstractmethod
    def removeWorker(self):
        pass

    @abstractmethod
    def updateWorkerConfig(self):
        pass



