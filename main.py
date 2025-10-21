from modules.ram import Ram
from modules.program import Program
from modules.processor import Processor
from modules.tasks import Task, TaskOperation

task1 = Task()
task1.add_operation(TaskOperation.ALLOC(3))
task1.add_operation(TaskOperation.CALC())


task2 = Task()
task2.add_operation(TaskOperation.ALLOC(10))
task2.add_operation(TaskOperation.CALC())
task2.add_operation(TaskOperation.CALC())

task3 = Task()
task3.add_operation(TaskOperation.CALC())
task3.add_operation(TaskOperation.CALC())
task3.add_operation(TaskOperation.CALC())
task3.add_operation(TaskOperation.CALC())




processor = Processor(ram=Ram(size=20, clock_speed=4), concurrency=2)
processor.task_stack = [task1, task2, task3]
processor.exaust(max_clock=100, env="display")