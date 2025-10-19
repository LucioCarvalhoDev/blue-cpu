
class TaskOperation:
    def __init__(self, operator, argument):
        self.operator = operator
        self.argument = argument
    
    def __repr__(self):
        return f"{self.operator}({self.argument  or '1'})"

class Task:
    id = 0
    def __init__(self, operations=None):
        if not operations:
            operations = list()
        self.id = f"Task:{Task.id:02}"
        Task.id += 1
        self.operations = operations
        self.allocations = []
    
    def __repr__(self):
        return f"{self.id} {" ".join(map(str, self.operations))}"

    def add_operation(self, operator, argument):
        self.operations.append(TaskOperation(operator, argument))
        return self
    
    def scale_operation(self, scale):
        self.operations = self.operations * scale
