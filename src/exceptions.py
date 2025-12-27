"""Custom exceptions for the todo application.

This module defines application-specific exceptions for clear error handling
and testable error conditions.
"""


class TodoError(Exception):
    """Base exception for all todo application errors.

    All application-specific exceptions inherit from this class,
    allowing callers to catch all todo errors with a single except clause.
    """

    pass


class TaskNotFoundError(TodoError):
    """Raised when a task with the specified ID does not exist.

    Attributes:
        task_id: The ID that was not found.
    """

    def __init__(self, task_id: int) -> None:
        self.task_id = task_id
        super().__init__(f"Task not found: ID {task_id}")


class ValidationError(TodoError):
    """Raised when input validation fails.

    Used for business rule violations such as empty titles or invalid formats.
    """

    pass
