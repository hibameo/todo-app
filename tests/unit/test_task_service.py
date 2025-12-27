"""Unit tests for the TaskService."""

import pytest

from src.exceptions import TaskNotFoundError, ValidationError
from src.services.task_service import TaskService


class TestAddTask:
    """Tests for TaskService.add_task()."""

    def test_add_task_success(self) -> None:
        """Adding a task returns a new Task with assigned ID."""
        service = TaskService()

        task = service.add_task("Buy groceries")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.completed is False

    def test_add_task_increments_id(self) -> None:
        """Each new task gets an incremented ID."""
        service = TaskService()

        task1 = service.add_task("First")
        task2 = service.add_task("Second")
        task3 = service.add_task("Third")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_empty_title_raises(self) -> None:
        """Adding a task with empty title raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError, match="cannot be empty"):
            service.add_task("")

    def test_add_task_whitespace_title_raises(self) -> None:
        """Adding a task with whitespace-only title raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError, match="cannot be empty"):
            service.add_task("   ")

    def test_add_task_strips_whitespace(self) -> None:
        """Task title is stripped of leading/trailing whitespace."""
        service = TaskService()

        task = service.add_task("  Buy groceries  ")

        assert task.title == "Buy groceries"

    def test_add_task_long_title_truncates(self) -> None:
        """Task title longer than 200 chars is truncated."""
        service = TaskService()
        long_title = "A" * 250

        task = service.add_task(long_title)

        assert len(task.title) == 200
        assert task.title == "A" * 200


class TestGetTask:
    """Tests for TaskService.get_task()."""

    def test_get_task_exists(self) -> None:
        """Getting an existing task returns the task."""
        service = TaskService()
        added = service.add_task("Test")

        retrieved = service.get_task(added.id)

        assert retrieved is not None
        assert retrieved.id == added.id
        assert retrieved.title == "Test"

    def test_get_task_not_exists(self) -> None:
        """Getting a non-existent task returns None."""
        service = TaskService()

        result = service.get_task(999)

        assert result is None


class TestGetAllTasks:
    """Tests for TaskService.get_all_tasks()."""

    def test_get_all_tasks_empty(self) -> None:
        """Getting all tasks from empty service returns empty list."""
        service = TaskService()

        tasks = service.get_all_tasks()

        assert tasks == []

    def test_get_all_tasks_multiple(self) -> None:
        """Getting all tasks returns all added tasks."""
        service = TaskService()
        service.add_task("First")
        service.add_task("Second")
        service.add_task("Third")

        tasks = service.get_all_tasks()

        assert len(tasks) == 3
        titles = [t.title for t in tasks]
        assert "First" in titles
        assert "Second" in titles
        assert "Third" in titles

    def test_get_all_tasks_returns_copy(self) -> None:
        """Modifying returned list doesn't affect storage."""
        service = TaskService()
        service.add_task("Test")

        tasks = service.get_all_tasks()
        tasks.clear()

        assert len(service.get_all_tasks()) == 1


class TestUpdateTask:
    """Tests for TaskService.update_task()."""

    def test_update_task_success(self) -> None:
        """Updating a task changes its title."""
        service = TaskService()
        task = service.add_task("Original")

        updated = service.update_task(task.id, "Updated")

        assert updated.title == "Updated"
        assert service.get_task(task.id).title == "Updated"

    def test_update_task_not_found(self) -> None:
        """Updating non-existent task raises TaskNotFoundError."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError) as exc_info:
            service.update_task(999, "New title")

        assert exc_info.value.task_id == 999

    def test_update_task_empty_title_raises(self) -> None:
        """Updating with empty title raises ValidationError."""
        service = TaskService()
        task = service.add_task("Original")

        with pytest.raises(ValidationError, match="cannot be empty"):
            service.update_task(task.id, "")

    def test_update_task_preserves_completed_status(self) -> None:
        """Updating title doesn't change completed status."""
        service = TaskService()
        task = service.add_task("Original")
        service.mark_complete(task.id)

        updated = service.update_task(task.id, "Updated")

        assert updated.completed is True


class TestDeleteTask:
    """Tests for TaskService.delete_task()."""

    def test_delete_task_success(self) -> None:
        """Deleting a task removes it from storage."""
        service = TaskService()
        task = service.add_task("To delete")

        result = service.delete_task(task.id)

        assert result is True
        assert service.get_task(task.id) is None

    def test_delete_task_not_found(self) -> None:
        """Deleting non-existent task raises TaskNotFoundError."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError) as exc_info:
            service.delete_task(999)

        assert exc_info.value.task_id == 999

    def test_delete_task_id_not_reused(self) -> None:
        """Deleted task IDs are not reused."""
        service = TaskService()
        task1 = service.add_task("First")
        service.delete_task(task1.id)

        task2 = service.add_task("Second")

        assert task2.id != task1.id
        assert task2.id == 2


class TestMarkComplete:
    """Tests for TaskService.mark_complete()."""

    def test_mark_complete_success(self) -> None:
        """Marking a task complete sets completed to True."""
        service = TaskService()
        task = service.add_task("Test")

        updated = service.mark_complete(task.id)

        assert updated.completed is True
        assert service.get_task(task.id).completed is True

    def test_mark_complete_not_found(self) -> None:
        """Marking non-existent task complete raises TaskNotFoundError."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError) as exc_info:
            service.mark_complete(999)

        assert exc_info.value.task_id == 999

    def test_mark_complete_already_complete(self) -> None:
        """Marking already complete task stays complete."""
        service = TaskService()
        task = service.add_task("Test")
        service.mark_complete(task.id)

        updated = service.mark_complete(task.id)

        assert updated.completed is True


class TestMarkIncomplete:
    """Tests for TaskService.mark_incomplete()."""

    def test_mark_incomplete_success(self) -> None:
        """Marking a task incomplete sets completed to False."""
        service = TaskService()
        task = service.add_task("Test")
        service.mark_complete(task.id)

        updated = service.mark_incomplete(task.id)

        assert updated.completed is False
        assert service.get_task(task.id).completed is False

    def test_mark_incomplete_not_found(self) -> None:
        """Marking non-existent task incomplete raises TaskNotFoundError."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError) as exc_info:
            service.mark_incomplete(999)

        assert exc_info.value.task_id == 999

    def test_mark_incomplete_already_incomplete(self) -> None:
        """Marking already incomplete task stays incomplete."""
        service = TaskService()
        task = service.add_task("Test")

        updated = service.mark_incomplete(task.id)

        assert updated.completed is False
