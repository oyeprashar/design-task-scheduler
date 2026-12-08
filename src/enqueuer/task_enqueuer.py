from abc import ABC, abstractmethod


class Enqueuer(ABC):

    @abstractmethod
    def enqueue(self, task, queueID):
        pass

    @abstractmethod
    def dequeue(self, type, queueID):
        pass

    @abstractmethod
    def registerQueue(self, queueID, queue):
        pass

    @abstractmethod
    def removeQueue(self, queueID):
        pass

