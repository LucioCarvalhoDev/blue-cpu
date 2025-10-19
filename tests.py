import random
from modules.tasks import Task, TaskOperation
from modules.ram import Pointer, Ram
from modules.program import Program
from modules.processor import Processor

def rule_emphyt_ram(ram):
    assert len(ram.buffer.keys()) == 0, f"Error: ram.buffer must be emphyt, instead ({ram.buffer.keys()})"

def rule_clock(processor, clock):
    assert processor.clock == clock, f"Error: processor.clock must be {clock}, istead ({processor.clock}); {processor.clock - clock} to many clocks"

def rule_emphy_tasks(processor):
    assert len(processor.task_stack) == 0, f"Error: processor.task_stack must be emphyt, istead ({processor.task_stack})"

def test_simpleton(size=10):
    Task.id = 0
    tasks = [Task(operations=
                [TaskOperation(operator="CALC", argument=None)] * size
            )]
    
    processor = Processor(ram=Ram(size=1, clock_speed=1), concurrency=0)
    processor.task_stack = tasks
    processor.exaust(size, env="test")

    rule_emphyt_ram(processor.ram)
    rule_clock(processor, size)
    rule_emphy_tasks(processor)

    print(f"Ok test_simpleton(size={size})")

def test_ram_single_alloc_overflow():
    _RAM_SIZE = 10
    Task.id = 0
    ram = Ram(_RAM_SIZE, clock_speed=1)
    
    task = Task(operations=[])
    
    # ALLOC Bigger than memory
    
    task.add_operation("ALLOC", _RAM_SIZE + 1)
    token = ram.alloc(task.id, task.operations[0].argument)
    pointer, chunck_size = ram.get_allocation(token)

    assert pointer == None, f"pointer must be None, instead ({pointer})"
    print("Ok test_ram_single_alloc_overflow()")

def test_ram_free():
    Task.id = 0
    ram = Ram(10, clock_speed=1)
    
    task = Task(operations=[])
    for _ in range(11):
        task.add_operation("ALLOC", 1)

    allocation_tokens = []
    
    for operation in task.operations:
        allocation_tokens.append(ram.alloc(task.id, operation.argument))
    
    chuncks = list(map(ram.get_allocation, allocation_tokens))

    assert str(ram) == ("1" * 10), f"Error: ram must be full"

    invalid_pointer, _ = chuncks.pop()
    assert invalid_pointer == None, f"Error: last_pointer must be None, instead ({invalid_pointer})"
    del invalid_pointer

    for [mem, _] in chuncks:
        ram.free(mem, 1)
    
    assert str(ram) == ("0" * 10), f"Error: ram must be emphty"

def test_processor_exaust():
    processor = Processor(ram=Ram(10, clock_speed=10), concurrency=0)

    blocking_task = Task(operations=[])
    blocking_task.add_operation("ALLOC", 2)

    ready_task = Task(operations=[])
    ready_task.add_operation("CALC", 1)
    ready_task.add_operation("CALC", 1)
    ready_task.add_operation("CALC", 1)

    task_list = [blocking_task, ready_task]
    
    processor.task_stack = task_list
    processor.exaust(max_clock=20, env="test")

    rule_emphy_tasks(processor)
    rule_emphyt_ram(processor.ram)

test_simpleton(1)
test_simpleton(2)
test_simpleton(999)
test_ram_single_alloc_overflow()
test_ram_free()
test_processor_exaust()