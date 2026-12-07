from src.enqueuer.task_enqueuer import Enqueuer


class SimpleEnqueuer(Enqueuer):

    def __init__(self):
        self.queueDict = {}

    def enqueue(self, task, queueID):

        if queueID not in self.queueDict:
            raise KeyError("queue is not registered")

        queue = self.queueDict[queueID]

        enqueue

        pass

    def dequeue(self, type, queueID):
        pass

    def registerQueue(self, queueID):
        pass

    def removeQueue(self, queueID):
        pass

