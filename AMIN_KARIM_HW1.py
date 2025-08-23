def next_greater_element(arr):
    stack = []
    result = [-1] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        while stack and stack[-1] <= arr[i]:
            stack.pop()
        if stack:
            result[i] = stack[-1]
        stack.append(arr[i])
    
    return result

arr = [2, 1, 4, 3]
print(next_greater_element(arr))

#------------------------------------------------------------------------------------------------------------------------

def browser_simulation():
    current_page = "http://homepage.com"
    back_stack = []
    forward_stack = []
    
    while True:
        command = input().strip()
        if command == "QUIT":
            break     
        if command.startswith("VISIT"):
            parts = command.split()
            if len(parts) < 2:
                print("Ignored")
            else:
                url = parts[1]
                back_stack.append(current_page)
                current_page = url
                forward_stack.clear()
                print(current_page)
        
        elif command == "BACK":
            if not back_stack:
                print("Ignored")
            else:
                forward_stack.append(current_page)
                current_page = back_stack.pop()
                print(current_page)
        
        elif command == "FORWARD":
            if not forward_stack:
                print("Ignored")
            else:
                back_stack.append(current_page)
                current_page = forward_stack.pop()
                print(current_page)
        else:
            print("Ignored")

browser_simulation()

#--------------------------------------------------------------------------------------------------------------------

class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

def insert_into_sorted_circular_list(head: Node, insertVal: int) -> Node:
    new_node = Node(insertVal)
    if not head:
        new_node.next = new_node
        return new_node
    prev, curr = head, head.next
    while True:
        if prev.val <= insertVal <= curr.val:
            break
        if prev.val > curr.val:
            if insertVal >= prev.val or insertVal <= curr.val:
                break
        prev, curr = curr, curr.next
        if prev == head:
            break

    prev.next = new_node
    new_node.next = curr

    return head

def print_list(head):
    result = []
    if head is None:
        return result
    current = head
    while True:
        result.append(current.val)
        current = current.next
        if current == head:
            break
    return result

node1 = Node(3)
node2 = Node(4)
node3 = Node(1)
node1.next = node2
node2.next = node3
node3.next = node1

updated_head = insert_into_sorted_circular_list(node1, 2)
print(print_list(updated_head))

#------------------------------------------------------------------------------------------------------------------------

class Node:
    def __init__(self, pid, burst_time):
        self.pid = pid
        self.burst_time = burst_time
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.tail = None

    def append(self, pid, burst_time):
        new_node = Node(pid, burst_time)
        if not self.tail:
            self.tail = new_node
            new_node.next = new_node
        else:
            new_node.next = self.tail.next
            self.tail.next = new_node
            self.tail = new_node

    def remove(self, node):
        if node == self.tail and node.next == self.tail:
            self.tail = None
        else:
            current = self.tail
            while current.next != node:
                current = current.next
            current.next = node.next
            if node == self.tail:
                self.tail = current

    def display(self):
        if self.is_empty():
            return "No processes left."
        result = []
        current = self.tail.next
        while True:
            result.append(f"Process {current.pid}: Remaining Burst Time = {current.burst_time}")
            current = current.next
            if current == self.tail.next:
                break
        return "\n".join(result)

    def is_empty(self):
        return self.tail is None

def round_robin_scheduler(processes, quantum_time):
    process_list = CircularLinkedList()
    for pid, burst_time in processes:
        process_list.append(pid, burst_time)

    print("Processes in the list:")
    print(process_list.display())

    timestamp = 0
    current = process_list.tail.next

    print("\nStarting Round Robin Scheduling:\n")
    
    while not process_list.is_empty():
        print(f"Timestamp: {timestamp}, Currently processing PID: {current.pid}")
        if current.burst_time > quantum_time:
            current.burst_time -= quantum_time
            print(f"Process {current.pid} now has {current.burst_time} units remaining.\n")
            timestamp += quantum_time
        else:
            timestamp += current.burst_time
            print(f"Process {current.pid} completed.\n")
            next_process = current.next
            process_list.remove(current)
            current = next_process
            if process_list.is_empty():
                break
            continue
        current = current.next
    print(f"All processes completed.\nTotal time elapsed: {timestamp} units.")

processes = [(1, 10), (2, 5), (3, 8)]
quantum_time = 4

round_robin_scheduler(processes, quantum_time)