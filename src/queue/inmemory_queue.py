from src.queue.queue import Queue
import heapq
from collections import deque


class inmemoryQueue(Queue):

    def __init__(self, maxSize):
        self.taskQueue = deque([])
        self.taskHeap = []
        self.currentSize = 0
        self.maxSize = maxSize
        self.currentTaskIds = set()

    def isDuplicate(self, task):
        if task.id in self.currentTaskIds:
            return True

        return False

    def popFirst(self):

        if len(self.taskQueue) == 0:
            return None

        self.currentSize -= 1
        poppedElement = self.taskQueue.popleft()
        self.taskHeap.remove(poppedElement)
        self.currentTaskIds.remove(poppedElement.id)
        return poppedElement

    def popLast(self):
        if len(self.taskQueue) == 0:
            return None

        self.currentSize -= 1
        poppedElement = self.taskQueue.pop()
        self.taskHeap.remove(poppedElement)
        self.currentTaskIds.remove(poppedElement.id)
        return poppedElement

    def popHighestPriority(self):

        if len(self.taskQueue) == 0:
            return None

        self.currentSize -= 1
        poppedTask = heapq.heappop(self.taskHeap)
        self.taskQueue.remove(poppedTask)
        self.currentTaskIds.remove(poppedTask.id)
        return poppedTask


    def append(self, task):
        if len(self.taskQueue) == self.maxSize:
            raise RuntimeError("queue is full")

        if self.isDuplicate(task):
            raise ValueError("duplicate task, failed to enqueue")

        self.currentSize += 1
        self.taskQueue.append(task)
        heapq.heappush(self.taskHeap, task)
        self.currentTaskIds.add(task.id)
        return True

    def flushQueue(self):
        pass

