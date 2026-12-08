from abc import ABC, abstractmethod

class Queue(ABC):

    @abstractmethod
    def popFirst(self):
        pass

    @abstractmethod
    def popLast(self):
        pass

    @abstractmethod
    def popHighestPriority(self):
        pass

    @abstractmethod
    def append(self, task):
        pass

    @abstractmethod
    def flushQueue(self):
        pass
