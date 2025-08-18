class Task:
    def __init__(self):
        self.task = set()
        print("list created")

    def add_task(self, name_task):
        self.task.add(name_task)
        return self.task

    def remove_task(self, name):
        self.task.remove(name)
        return self.task

    def show_task(self):
        return self.task
