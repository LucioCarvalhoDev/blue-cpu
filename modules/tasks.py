
class TaskOperation:
    def __init__(self, operator, argument):
        self.operator = operator
        self.argument = argument
    
    def __repr__(self):
        return f"{self.operator}({self.argument  or '1'})"
    
    @staticmethod
    def ALLOC(chunck_size: int):
        if not isinstance(chunck_size, int):
            raise TypeError(f"SUSP instruction argument must be int, instead ({type(chunck_size)})")
        return TaskOperation("ALLOC", chunck_size)
    
    @staticmethod
    def CALC():
        return TaskOperation("CALC", 1)
    
    @staticmethod
    def SUSP(sleep_time):
        if not isinstance(sleep_time, int):
            raise TypeError(f"SUSP instruction argument must be int, instead ({type(sleep_time)})")
        return TaskOperation("SUSP", sleep_time)

class Task:
    instance_counter:int = 0
    def __init__(self, operations=None):
        if not operations:
            operations = list()
        self.id = f"Task:{Task.instance_counter:02}"
        Task.instance_counter= Task.instance_counter + 1
        self.operations = operations
        self.allocations = []
    
    def __repr__(self):
        return f"{self.instance_counter} {" ".join(map(str, self.operations))}"

    def add_operation(self, task_operation):
        if not isinstance(task_operation, TaskOperation):
            raise TypeError(f"task_operation must be TaskOperation, instead ({type(task_operation)})")
        self.operations.append(task_operation)
        return self
    
    def scale_operation(self, scale):
        self.operations = self.operations * scale
