import random
from .tasks import Task, TaskOperation

class Program:
    def __init__(self, complexity, config={"max-ram": 10}):
        self.config = config
        self.complexity = complexity
        self.tasks = []
    
    def execute(self, input_factor=1):
        operations = []
        for _ in range(self.complexity * input_factor):
            op = random.choice(["ALLOC", "CALC", "CALC", "CALC"])
            match op:
                case "ALLOC": op = TaskOperation(op, random.randrange(1, self.config["max-ram"]//2))
                case "CALC": op = TaskOperation(op, argument=None)
                
            operations.append(op)
        return Task(operations=operations)
