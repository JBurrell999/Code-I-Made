from collections import deque

class StackInAQueue:
    def __init__(self):
        self.queue = deque()
    
    def push(self, item):
        self.queue.append(item)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from an empty stack")
        return self.queue.popleft()
    
    def __len__(self):
        return len(self.queue)
    
    def top(self):
        if self.is_empty():
            raise IndexError("Top from an empty stack")
        return self.queue[0]
    
    def is_empty(self):
        return len(self.queue) == 0

    def push_k_items(self, k, items):
        if k > len(self.queue):
            raise ValueError("k cannot be greater than the current size of the stack")
        
        for item in items[:k]:
            self.queue.append(item)
        
        total_length = len(self.queue)
        for _ in range(total_length - k):
            self.queue.append(self.queue.popleft())