from abc import ABC, abstractmethod

class Worker(ABC):

    def __init__(self, readyQueue):
        self.readyQueue = readyQueue

    @abstractmethod
    def execute(self, task):
        pass

