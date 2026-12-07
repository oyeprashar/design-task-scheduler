class Task:

    def __init__(self, id, body, requiredWorder):
        self.id = id
        self.requiredWorder = requiredWorder
        self.body = body # we marshall the string into struct