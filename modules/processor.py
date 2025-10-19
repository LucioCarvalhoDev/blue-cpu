from modules.tasks import Task, TaskOperation

class Processor:
    def __init__(self, ram, concurrency=1):
        self.concurrency =  concurrency
        self.task_cursor = 0
        self.task_stack = []
        self.ram = ram
        self.clock = -1
      
    def cicle_tasks(self):
        limiter = min(self.concurrency, len(self.task_stack)-1)
        
        if (self.task_cursor > limiter):
            self.task_cursor = 0

        res = self.task_cursor
        self.task_cursor += 1
        
        return res

    def exec(self, prog, input_factor=1):
        self.task_stack.append(prog.execute(input_factor))
    
    def exaust(self, max_clock = 20, env="display"):
        if env == "display":
            print(self.task_stack)
        
        start_clock = self.clock + 1
        booklog = []
        while (len(self.task_stack) and ((self.clock - start_clock) < max_clock)):
            self.clock += 1

            task_cursor = self.cicle_tasks()
            task = self.task_stack[task_cursor]
            
            log = []
            log.append(["Clock:    ", self.clock])
            log.append(["Stack:    ", self.task_stack])
            log.append(["Task:     ", task_cursor])
            log.append(["Ram Mask: ", self.ram])
            log.append(["Ram Buff: ", self.ram.buffer])

            if (len(task.operations) == 0):
                log.append(["Act:      ", f"Limpando {task.id}"])
                dropped_task = self.task_stack.pop(task_cursor)
                for [pointer, size] in dropped_task.allocations:
                    self.ram.free(pointer, size)
                
            else:
                instruction = task.operations[0]
                log.append(["Act:      ", f"Processando {instruction.operator} em {task.id}"])

                match task.operations[0].operator:
                    case "ALLOC":
                        buffer_token = self.ram.alloc(id=task.id, size=task.operations[0].argument)
                        task.operations[0] = TaskOperation(operator="WAIT", argument=[self.clock + self.ram.clock_speed, buffer_token])
                    case "WAIT":
                        if task.operations[0].argument[0] <= self.clock:
                            allocation_token = task.operations.pop(0).argument[1]

                            pointer, size = self.ram.get_allocation(allocation_token)
                            if pointer:
                                task.allocations.append([pointer, size])
                    case "SUSP":
                        task.operations[0] = TaskOperation("SLEEP", instruction.argument + self.clock)
                    case "SLEEP":
                        if instruction.argument <= self.clock:
                            task.operations.pop(0)
                    case "CALC":
                        task.operations.pop(0)
            
            booklog.append(log)
            if (env == "display"):
                for [label, message] in log:
                    print(label, message)
                print("")
        
        return booklog
