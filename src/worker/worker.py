from abc import ABC, abstractmethod

class Worker(ABC):

    def __init__(self, queueDict):
        self.queueDict = queueDict

    @abstractmethod
    def execute(self, task):
        pass