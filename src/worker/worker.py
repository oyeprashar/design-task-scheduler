from abc import ABC, abstractmethod

class Worker(ABC):

    @abstractmethod
    def execute(self, task):
        pass