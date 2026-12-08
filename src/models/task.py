class Task:

    def __init__(self, id, body, workerID, priority):
        self.id = id
        self.workerID = workerID
        self.body = body # we marshall the string into struct
        self.priority = priority # smaller is better

    # smaller priority == most important
    def __lt__(self, other):
        return self.priority <= other.priority