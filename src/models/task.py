"""Task model for the todo application.

Defines the Task dataclass representing a single todo item.
"""

from dataclasses import dataclass, field


@dataclass
class Task:
    """Represents a single task in the todo list.

    Attributes:
        id: Unique identifier, auto-assigned by TaskService, immutable after creation.
        title: Task description, 1-200 characters.
        completed: Completion status, defaults to False.

    Example:
        >>> task = Task(id=1, title="Buy groceries")
        >>> task.completed
        False
        >>> task.completed = True
        >>> task.completed
        True
    """

    id: int
    title: str
    completed: bool = field(default=False)

    def __post_init__(self) -> None:
        """Validate task attributes after initialization."""
        if not isinstance(self.id, int) or self.id < 1:
            raise ValueError("Task ID must be a positive integer")
        if not isinstance(self.title, str):
            raise ValueError("Task title must be a string")
        if not isinstance(self.completed, bool):
            raise ValueError("Task completed must be a boolean")
