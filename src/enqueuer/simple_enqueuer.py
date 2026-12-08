from src.enqueuer.task_enqueuer import Enqueuer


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
            # TODO : we should log on a prod
            print("Failed to enqueue")
            return False

        return True

    def dequeue(self, type, queueID):

        if queueID not in self.queueDict:
            raise KeyError("queue is not registered")

        q = self.queueDict[queueID]

        if type == "first":
            pass

        elif type == "last":
            pass

        elif type == "priority":
            pass


        raise ValueError("invalid type")

    def registerQueue(self, queueID):
        pass

    def removeQueue(self, queueID):
        pass

