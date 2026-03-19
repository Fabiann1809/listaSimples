class TaskNode:
    _id_counter = 0

    PRIORITY_MAP = {
        "alta": 1,
        "media": 2,
        "baja": 3
    }

    def __init__(self, description: str, priority: str):
        TaskNode._id_counter += 1
        self._task_id: int = TaskNode._id_counter
        self._description: str = description
        self._priority: str = priority.lower()
        self._priority_value: int = self.PRIORITY_MAP.get(self._priority, 3)
        self._completed: bool = False
        self._next_node: 'TaskNode | None' = None

    @property
    def task_id(self) -> int:
        return self._task_id

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: str):
        self._description = value

    @property
    def priority(self) -> str:
        return self._priority

    @property
    def priority_value(self) -> int:
        return self._priority_value

    @property
    def completed(self) -> bool:
        return self._completed

    @property
    def next_node(self) -> 'TaskNode | None':
        return self._next_node

    @next_node.setter
    def next_node(self, node: 'TaskNode | None'):
        self._next_node = node

    def mark_as_completed(self):
        self._completed = True

    def get_status_label(self) -> str:
        return "✅ Completada" if self._completed else "⏳ Pendiente"

    def __str__(self) -> str:
        status = self.get_status_label()
        return f"[ID: {self._task_id}] {self._description} | Prioridad: {self._priority.capitalize()} | Estado: {status}"

    def __repr__(self) -> str:
        return f"TaskNode(id={self._task_id}, desc='{self._description}', priority='{self._priority}', completed={self._completed}, next={'None' if self._next_node is None else self._next_node.task_id})"
