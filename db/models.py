class Root:
    id: int = 0


class User(Root):
    name: str = ""


class Task(Root):
    def __init__(self, owner: User, title: str):
        self.owner: User = owner
        self.title = title
        self.done = False
