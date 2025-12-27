"""Task service for managing todo tasks.

Provides business logic for CRUD operations on tasks with in-memory storage.
"""

from src.exceptions import TaskNotFoundError, ValidationError
from src.models.task import Task


class TaskService:
    """Manages task operations with in-memory storage.

    This service handles all business logic for task management including
    creation, retrieval, updates, deletion, and status changes.

    Attributes:
        _tasks: Internal dictionary storing tasks by ID.
        _next_id: Counter for generating unique task IDs.

    Example:
        >>> service = TaskService()
        >>> task = service.add_task("Buy groceries")
        >>> task.id
        1
        >>> service.mark_complete(1)
        >>> service.get_task(1).completed
        True
    """

    # Maximum allowed title length
    MAX_TITLE_LENGTH: int = 200

    def __init__(self) -> None:
        """Initialize the task service with empty storage."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def _validate_title(self, title: str) -> str:
        """Validate and normalize a task title.

        Args:
            title: The title to validate.

        Returns:
            The validated and stripped title, truncated if necessary.

        Raises:
            ValidationError: If title is empty or whitespace-only.
        """
        if not title or not title.strip():
            raise ValidationError("Task title cannot be empty")

        title = title.strip()

        # Truncate if too long (with warning handled by caller if needed)
        if len(title) > self.MAX_TITLE_LENGTH:
            title = title[: self.MAX_TITLE_LENGTH]

        return title

    def add_task(self, title: str) -> Task:
        """Add a new task to the todo list.

        Args:
            title: The task description (1-200 characters).

        Returns:
            The newly created Task with assigned ID.

        Raises:
            ValidationError: If title is empty or whitespace-only.
        """
        validated_title = self._validate_title(title)

        task = Task(id=self._next_id, title=validated_title, completed=False)
        self._tasks[self._next_id] = task
        self._next_id += 1

        return task

    def get_task(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task if found, None otherwise.
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks in the todo list.

        Returns:
            A list of all tasks, ordered by ID. Returns empty list if no tasks.
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: str) -> Task:
        """Update a task's title.

        Args:
            task_id: The ID of the task to update.
            title: The new title for the task.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
            ValidationError: If the new title is empty or whitespace-only.
        """
        task = self._tasks.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        validated_title = self._validate_title(title)
        task.title = validated_title

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if the task was deleted.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)

        del self._tasks[task_id]
        return True

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        task = self._tasks.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        task.completed = True
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        task = self._tasks.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        task.completed = False
        return task
