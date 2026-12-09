from src.queue.inmemory_queue import Inmemoryqueue
from src.scheduler.task_scheduler import TaskScheduler
import threading


class SimpleScheduler(TaskScheduler):

    def __init__(self):
        self.registeredQueues = {}
        self.registeredWorkers = {}
        self.stopEvent = threading.Event()

    def enqueue(self, task):

        if task.queue_id not in self.registeredQueues:
            raise KeyError("queue not registered")

        q = self.registeredQueues[task.queue_id]
        q.append(task)
        return task.task_id


    def dequeue(self, type, queueID):
        pass

    def registerQueue(self, queueConfig):
        self.registeredQueues[queueConfig.queue_id] = Inmemoryqueue(queueConfig.max_size)
        return queueConfig.queue_id

    def removeQueue(self, queueID):
        pass

    def updateQueueConfig(self):
        pass

    def registerWorker(self):
        pass

    def removeWorker(self):
        pass

    def updateWorkerConfig(self):
        pass

    def start(self):
        self.schedulerThread = threading.Thread(
            target=self.run,
            daemon=True
        )
        self.schedulerThread.start()

    def moveToReadyQueue(self):
        # TODO : calls each queue, implement
        print("------ moveToReadyQueue was called")
        return True

    def run(self):
        while not self.stopEvent.is_set():
            self.moveToReadyQueue()
            self.stopEvent.wait(timeout=1)

    def stop(self):
        self.stopEvent.set()
        self.schedulerThread.join()






