class Pointer:
    def __init__(self, address):
        if address < 0:
            raise ValueError(f"Pointer address invalid ({address})")
        self.address = address
    
    def __repr__(self):
        return f"${self.address}"

class BufferToken:
    key = 1

    def __init__(self, task_id):
        if BufferToken.key >= 100:
            BufferToken.key = 0
        self.value = f"{task_id}#{BufferToken.key:02}"
        BufferToken.key +=1
    
    def __repr__(self):
        return f"{self.value}"

class Ram:
    def __init__(self, size, clock_speed):
        self.clock_speed = clock_speed
        self.size = size
        self.memory_mask = [0] * self.size # 0: free, 1: reserved
        self.buffer_tokens = []
        self.buffer = {}
    
    def get(self, location):
        if not isinstance(location, Pointer):
            raise TypeError(f"location must be a Pointer, instead was (${type(location)})")
        
        return self.memory_mask[location.address]

    def get_allocation(self, buffer_token):
        if not isinstance(buffer_token, BufferToken):
            raise TypeError("Error: buffer_token must be BufferToken, instead ({buffer_token})")
        
        result = self.buffer[buffer_token.value]
        del self.buffer[buffer_token.value]
        return result
    
    def collect(self, id):
        result = self.buffer[id].pop(0)
        if len(self.buffer[id]) == 0:
            del self.buffer[id]
        return result
    
    def alloc(self, id, size):
        pointer = 0
        free_space = 0

        while (((pointer + size) <= self.size) and (free_space < size)):
            pointer += free_space
            free_space = 0

            for i in range(pointer, pointer + size):
                if self.memory_mask[i] != 0:
                    pointer += 1
                    break
                free_space += 1
                
        if (free_space == size):
            for i in range(size):
                self.memory_mask[pointer + i] = 1

            token = BufferToken(id)
            self.buffer[token.value] = [Pointer(pointer), free_space]
            return token
        
        token = BufferToken(id)
        self.buffer[token.value] = [None, None]
        return token
    
    def free(self, location, size):
        if not isinstance(location, Pointer):
            raise TypeError(f"location must be a Pointer, instead was (${type(location)})")
        
        for address in range(location.address, location.address+size):
            self.memory_mask[address] = 0
    
    def __repr__(self):
        return f"{''.join(map(str, self.memory_mask))}"
