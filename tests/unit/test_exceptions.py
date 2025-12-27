"""Unit tests for custom exceptions."""

import pytest

from src.exceptions import TaskNotFoundError, TodoError, ValidationError


class TestTodoError:
    """Tests for the base TodoError exception."""

    def test_todo_error_can_be_raised(self) -> None:
        """TodoError can be raised with a message."""
        with pytest.raises(TodoError, match="Test error"):
            raise TodoError("Test error")

    def test_todo_error_is_exception(self) -> None:
        """TodoError inherits from Exception."""
        error = TodoError("Test")
        assert isinstance(error, Exception)


class TestTaskNotFoundError:
    """Tests for TaskNotFoundError exception."""

    def test_task_not_found_error_stores_id(self) -> None:
        """TaskNotFoundError stores the task ID."""
        error = TaskNotFoundError(42)
        assert error.task_id == 42

    def test_task_not_found_error_message(self) -> None:
        """TaskNotFoundError has correct message format."""
        error = TaskNotFoundError(42)
        assert str(error) == "Task not found: ID 42"

    def test_task_not_found_error_is_todo_error(self) -> None:
        """TaskNotFoundError inherits from TodoError."""
        error = TaskNotFoundError(1)
        assert isinstance(error, TodoError)

    def test_task_not_found_error_can_be_raised(self) -> None:
        """TaskNotFoundError can be raised and caught."""
        with pytest.raises(TaskNotFoundError) as exc_info:
            raise TaskNotFoundError(99)

        assert exc_info.value.task_id == 99


class TestValidationError:
    """Tests for ValidationError exception."""

    def test_validation_error_can_be_raised(self) -> None:
        """ValidationError can be raised with a message."""
        with pytest.raises(ValidationError, match="Invalid input"):
            raise ValidationError("Invalid input")

    def test_validation_error_is_todo_error(self) -> None:
        """ValidationError inherits from TodoError."""
        error = ValidationError("Test")
        assert isinstance(error, TodoError)


class TestExceptionHierarchy:
    """Tests for exception inheritance hierarchy."""

    def test_catching_todo_error_catches_task_not_found(self) -> None:
        """Catching TodoError also catches TaskNotFoundError."""
        caught = False
        try:
            raise TaskNotFoundError(1)
        except TodoError:
            caught = True

        assert caught

    def test_catching_todo_error_catches_validation_error(self) -> None:
        """Catching TodoError also catches ValidationError."""
        caught = False
        try:
            raise ValidationError("Test")
        except TodoError:
            caught = True

        assert caught
