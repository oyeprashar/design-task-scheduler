from src.enqueuer.task_enqueuer import Enqueuer
from src.queue.queue import Queue


class SimpleEnqueuer(Enqueuer):

    def __init__(self):
        self.queueDict = {}

    def enqueue(self, task, queueID):

        if queueID not in self.queueDict:
            raise KeyError("queue is not registered")

        q = self.queueDict[queueID]

        try:
            q.append(task)

        except RuntimeError or ValueError:
            # we should log on a prod
            print("Failed to enqueue")
            return False

        return True

    def dequeue(self, type, queueID):

        if queueID not in self.queueDict:
            raise KeyError("queue is not registered")

        q = self.queueDict[queueID]

        if type == "first":
            return q.popFirst()

        elif type == "last":
            return q.popLast()

        elif type == "priority":
            return q.popHighestPriority()

        raise ValueError("invalid type")

    def registerQueue(self, queueID, queue):

        if not isinstance(queue, Queue):
            raise TypeError("invalid queue object")

        if queueID in self.queueDict:
            raise KeyError("queueID already exists!")

        self.queueDict[queueID] = queue
        return True


    def removeQueue(self, queueID):
        self.queueDict.pop(queueID, None)
        return True

