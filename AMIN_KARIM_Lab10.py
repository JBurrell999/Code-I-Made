import heapq

class TaskManager:
    def __init__(self):
        self.task_heap = []
        self.task_dict = {}
        self.counter = 0

    def add_task(self, task_name, priority_level):
        if task_name in self.task_dict:
            self.change_priority(task_name, priority_level)
        else:
            entry = (priority_level, self.counter, task_name)
            heapq.heappush(self.task_heap, entry)
            self.task_dict[task_name] = entry
            self.counter += 1

    def get_most_urgent_task(self):
        if self.task_heap:
            return self.task_heap[0][2]
        return None

    def finish_most_urgent_task(self):
        if self.task_heap:
            _, _, task_name = heapq.heappop(self.task_heap)
            del self.task_dict[task_name]
            return task_name
        return None

    def get_next_n_tasks(self, n):
        return [task[2] for task in heapq.nsmallest(n, self.task_heap)]

    def get_last_n_tasks(self, n):
        return [task[2] for task in heapq.nlargest(n, self.task_heap)]

    def change_priority(self, task_name, new_priority):
        if task_name in self.task_dict:
            old_entry = self.task_dict.pop(task_name)
            self.task_heap.remove(old_entry)
            heapq.heapify(self.task_heap)

            new_entry = (new_priority, self.counter, task_name)
            heapq.heappush(self.task_heap, new_entry)
            self.task_dict[task_name] = new_entry
            self.counter += 1
        else:
            self.add_task(task_name, new_priority)

if __name__ == "__main__":
    tm = TaskManager()
    tm.add_task("Task1", 2)
    tm.add_task("Task2", 1)
    tm.add_task("Task3", 5)
    tm.add_task("Task4", 3)

    print("Most urgent task:", tm.get_most_urgent_task())
    print("Finish most urgent task:", tm.finish_most_urgent_task())
    print("Most urgent task after finishing:", tm.get_most_urgent_task())

    tm.add_task("Task5", 4)
    print("Next 2 tasks:", tm.get_next_n_tasks(2))
    print("Last 2 tasks:", tm.get_last_n_tasks(2))

    tm.change_priority("Task3", 0)
    print("Most urgent task after priority change:", tm.get_most_urgent_task())
    print("Finish most urgent task:", tm.finish_most_urgent_task())
