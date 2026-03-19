from task_node import TaskNode

class TaskLinkedList:
    def __init__(self):
        self._head: TaskNode | None = None
        self._size: int = 0

    @property
    def head(self) -> TaskNode | None:
        return self._head

    @property
    def size(self) -> int:
        return self._size

    def add_by_priority(self, description: str, priority: str) -> TaskNode:
        # Inserta la tarea en orden según su prioridad (alta=1, baja=3)
        new_node = TaskNode(description, priority)

        if self._head is None or new_node.priority_value < self._head.priority_value:
            new_node.next_node = self._head
            self._head = new_node
        else:
            current = self._head
            while (current.next_node is not None and
                   current.next_node.priority_value <= new_node.priority_value):
                current = current.next_node
            new_node.next_node = current.next_node
            current.next_node = new_node

        self._size += 1
        return new_node

    def remove_by_id(self, task_id: int) -> bool:
        if self._head is None:
            return False

        if self._head.task_id == task_id:
            self._head = self._head.next_node
            self._size -= 1
            return True

        current = self._head
        while current.next_node is not None:
            if current.next_node.task_id == task_id:
                current.next_node = current.next_node.next_node
                self._size -= 1
                return True
            current = current.next_node

        return False

    def complete_task(self, task_id: int) -> bool:
        node = self.search_by_id(task_id)
        if node is not None:
            node.mark_as_completed()
            return True
        return False

    def search_by_id(self, task_id: int) -> TaskNode | None:
        current = self._head
        while current is not None:
            if current.task_id == task_id:
                return current
            current = current.next_node
        return None

    def search_by_keyword(self, keyword: str) -> list:
        results = []
        current = self._head
        while current is not None:
            if keyword.lower() in current.description.lower():
                results.append(current)
            current = current.next_node
        return results

    def get_next_pending(self) -> TaskNode | None:
        current = self._head
        while current is not None:
            if not current.completed:
                return current
            current = current.next_node
        return None

    def get_all_tasks(self) -> list:
        tasks = []
        current = self._head
        while current is not None:
            tasks.append(current)
            current = current.next_node
        return tasks

    def get_pending_tasks(self) -> list:
        tasks = []
        current = self._head
        while current is not None:
            if not current.completed:
                tasks.append(current)
            current = current.next_node
        return tasks

    def get_completed_tasks(self) -> list:
        tasks = []
        current = self._head
        while current is not None:
            if current.completed:
                tasks.append(current)
            current = current.next_node
        return tasks

    def is_empty(self) -> bool:
        return self._head is None

    def display(self) -> str:
        if self._head is None:
            return "La lista está vacía."

        result = ""
        current = self._head
        while current is not None:
            result += str(current)
            if current.next_node is not None:
                result += "\n  ↓ (next_node)\n"
            current = current.next_node
        return result

    def __str__(self) -> str:
        return f"TaskLinkedList(size={self._size}, head={self._head})"

    def __repr__(self) -> str:
        return self.__str__()
