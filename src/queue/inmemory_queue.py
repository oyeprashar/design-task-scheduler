from src.queue.queue import Queue
import heapq
from collections import deque


class Inmemoryqueue(Queue):

    def __init__(self, maxSize):
        self.scheduledQueue = deque([])
        self.maxSize = maxSize
        self.readyQueue = deque([])


    def popFirst(self):
        pass

    def popLast(self):
        pass

    def popHighestPriority(self):
        pass

    def moveToReadyQueue(self):
        pass

    def append(self, task):

        self.moveToReadyQueue()

        if len(self.scheduledQueue) >= self.maxSize:
            return False

        self.scheduledQueue.append(task)
        return True

    def flushQueue(self):
        pass
