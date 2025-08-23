class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

def get_cycle_length(node):
    slow, fast = node, node
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return calculate_cycle_length(slow)
    
    return 0

def calculate_cycle_length(slow):
    current = slow
    cycle_length = 0
    
    while True:
        current = current.next
        cycle_length += 1
        if current == slow:
            break
    
    return cycle_length
