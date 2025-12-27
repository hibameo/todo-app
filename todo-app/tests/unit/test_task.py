"""Unit tests for the Task model."""

import pytest

from src.models.task import Task


class TestTaskCreation:
    """Tests for Task creation and initialization."""

    def test_create_task_with_required_fields(self) -> None:
        """Task can be created with id and title."""
        task = Task(id=1, title="Buy groceries")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.completed is False

    def test_create_task_with_completed_true(self) -> None:
        """Task can be created with completed=True."""
        task = Task(id=1, title="Done task", completed=True)

        assert task.completed is True

    def test_task_default_completed_is_false(self) -> None:
        """Task defaults to incomplete status."""
        task = Task(id=1, title="New task")

        assert task.completed is False


class TestTaskEquality:
    """Tests for Task equality comparison."""

    def test_tasks_with_same_values_are_equal(self) -> None:
        """Two tasks with identical values are equal."""
        task1 = Task(id=1, title="Test", completed=False)
        task2 = Task(id=1, title="Test", completed=False)

        assert task1 == task2

    def test_tasks_with_different_ids_are_not_equal(self) -> None:
        """Tasks with different IDs are not equal."""
        task1 = Task(id=1, title="Test", completed=False)
        task2 = Task(id=2, title="Test", completed=False)

        assert task1 != task2

    def test_tasks_with_different_titles_are_not_equal(self) -> None:
        """Tasks with different titles are not equal."""
        task1 = Task(id=1, title="Test A", completed=False)
        task2 = Task(id=1, title="Test B", completed=False)

        assert task1 != task2


class TestTaskMutability:
    """Tests for Task field mutability."""

    def test_title_can_be_changed(self) -> None:
        """Task title can be modified after creation."""
        task = Task(id=1, title="Original")
        task.title = "Updated"

        assert task.title == "Updated"

    def test_completed_can_be_changed(self) -> None:
        """Task completed status can be modified after creation."""
        task = Task(id=1, title="Test")
        task.completed = True

        assert task.completed is True


class TestTaskValidation:
    """Tests for Task validation in __post_init__."""

    def test_invalid_id_zero_raises(self) -> None:
        """Task with ID 0 raises ValueError."""
        with pytest.raises(ValueError, match="positive integer"):
            Task(id=0, title="Test")

    def test_invalid_id_negative_raises(self) -> None:
        """Task with negative ID raises ValueError."""
        with pytest.raises(ValueError, match="positive integer"):
            Task(id=-1, title="Test")
