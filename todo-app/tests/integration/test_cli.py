"""Integration tests for the CLI interface."""

from io import StringIO
from unittest.mock import patch

import pytest

from src.cli.menu import Menu, MenuOption
from src.services.task_service import TaskService


class TestMenuDisplay:
    """Tests for menu display functionality."""

    def test_display_shows_all_options(self, capsys) -> None:
        """Menu display shows all seven options."""
        service = TaskService()
        menu = Menu(service)

        menu.display()

        output = capsys.readouterr().out
        assert "1. Add Task" in output
        assert "2. View Tasks" in output
        assert "3. Update Task" in output
        assert "4. Delete Task" in output
        assert "5. Mark Complete" in output
        assert "6. Mark Incomplete" in output
        assert "7. Exit" in output


class TestMenuGetChoice:
    """Tests for menu choice input."""

    def test_valid_choice_returns_option(self) -> None:
        """Valid numeric input returns corresponding MenuOption."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="1"):
            choice = menu.get_choice()

        assert choice == MenuOption.ADD_TASK

    def test_invalid_choice_returns_none(self) -> None:
        """Invalid input returns None."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="invalid"):
            choice = menu.get_choice()

        assert choice is None

    def test_out_of_range_choice_returns_none(self) -> None:
        """Out of range numeric input returns None."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="99"):
            choice = menu.get_choice()

        assert choice is None


class TestAddTaskFlow:
    """Tests for the add task flow."""

    def test_add_task_flow_success(self, capsys) -> None:
        """Adding a task shows success message with ID."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="Buy groceries"):
            menu._handle_add_task()

        output = capsys.readouterr().out
        assert "Task added successfully (ID: 1)" in output

    def test_add_task_flow_empty_title(self, capsys) -> None:
        """Adding empty title shows error message."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value=""):
            menu._handle_add_task()

        output = capsys.readouterr().out
        assert "Task title cannot be empty" in output


class TestViewTasksFlow:
    """Tests for the view tasks flow."""

    def test_view_tasks_empty(self, capsys) -> None:
        """Viewing empty task list shows no tasks message."""
        service = TaskService()
        menu = Menu(service)

        menu._handle_view_tasks()

        output = capsys.readouterr().out
        assert "No tasks found." in output

    def test_view_tasks_with_items(self, capsys) -> None:
        """Viewing tasks shows all tasks with status."""
        service = TaskService()
        service.add_task("First task")
        task2 = service.add_task("Second task")
        service.mark_complete(task2.id)
        menu = Menu(service)

        menu._handle_view_tasks()

        output = capsys.readouterr().out
        assert "[1] [ ] First task" in output
        assert "[2] [X] Second task" in output


class TestUpdateTaskFlow:
    """Tests for the update task flow."""

    def test_update_task_success(self, capsys) -> None:
        """Updating a task shows success message."""
        service = TaskService()
        service.add_task("Original")
        menu = Menu(service)

        with patch("builtins.input", side_effect=["1", "Updated"]):
            menu._handle_update_task()

        output = capsys.readouterr().out
        assert "Task updated successfully" in output

    def test_update_task_not_found(self, capsys) -> None:
        """Updating non-existent task shows error."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", side_effect=["99", "Updated"]):
            menu._handle_update_task()

        output = capsys.readouterr().out
        assert "Task not found: ID 99" in output


class TestDeleteTaskFlow:
    """Tests for the delete task flow."""

    def test_delete_task_success(self, capsys) -> None:
        """Deleting a task shows success message."""
        service = TaskService()
        service.add_task("To delete")
        menu = Menu(service)

        with patch("builtins.input", return_value="1"):
            menu._handle_delete_task()

        output = capsys.readouterr().out
        assert "Task deleted successfully" in output

    def test_delete_task_not_found(self, capsys) -> None:
        """Deleting non-existent task shows error."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="99"):
            menu._handle_delete_task()

        output = capsys.readouterr().out
        assert "Task not found: ID 99" in output


class TestMarkCompleteFlow:
    """Tests for the mark complete flow."""

    def test_mark_complete_success(self, capsys) -> None:
        """Marking task complete shows success message."""
        service = TaskService()
        service.add_task("Test task")
        menu = Menu(service)

        with patch("builtins.input", return_value="1"):
            menu._handle_mark_complete()

        output = capsys.readouterr().out
        assert "Task marked as complete" in output

    def test_mark_complete_not_found(self, capsys) -> None:
        """Marking non-existent task shows error."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="99"):
            menu._handle_mark_complete()

        output = capsys.readouterr().out
        assert "Task not found: ID 99" in output


class TestMarkIncompleteFlow:
    """Tests for the mark incomplete flow."""

    def test_mark_incomplete_success(self, capsys) -> None:
        """Marking task incomplete shows success message."""
        service = TaskService()
        task = service.add_task("Test task")
        service.mark_complete(task.id)
        menu = Menu(service)

        with patch("builtins.input", return_value="1"):
            menu._handle_mark_incomplete()

        output = capsys.readouterr().out
        assert "Task marked as incomplete" in output


class TestInvalidInput:
    """Tests for invalid input handling."""

    def test_invalid_menu_option(self) -> None:
        """Invalid menu option returns None from get_choice."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="abc"):
            choice = menu.get_choice()

        assert choice is None

    def test_invalid_task_id_format(self, capsys) -> None:
        """Non-numeric task ID shows error message."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="abc"):
            result = menu._get_task_id()

        output = capsys.readouterr().out
        assert "Invalid ID format" in output
        assert result is None

    def test_negative_task_id(self, capsys) -> None:
        """Negative task ID shows error message."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="-1"):
            result = menu._get_task_id()

        output = capsys.readouterr().out
        assert "Invalid ID format" in output
        assert result is None


class TestFullCrudCycle:
    """Integration test for complete CRUD cycle."""

    def test_full_crud_cycle(self, capsys) -> None:
        """Test complete cycle: add, view, update, complete, delete."""
        service = TaskService()
        menu = Menu(service)

        # Add task
        with patch("builtins.input", return_value="Test task"):
            menu._handle_add_task()
        output = capsys.readouterr().out
        assert "Task added successfully (ID: 1)" in output

        # View tasks
        menu._handle_view_tasks()
        output = capsys.readouterr().out
        assert "[1] [ ] Test task" in output

        # Update task
        with patch("builtins.input", side_effect=["1", "Updated task"]):
            menu._handle_update_task()
        output = capsys.readouterr().out
        assert "Task updated successfully" in output

        # Mark complete
        with patch("builtins.input", return_value="1"):
            menu._handle_mark_complete()
        output = capsys.readouterr().out
        assert "Task marked as complete" in output

        # Verify completed status in view
        menu._handle_view_tasks()
        output = capsys.readouterr().out
        assert "[1] [X] Updated task" in output

        # Delete task
        with patch("builtins.input", return_value="1"):
            menu._handle_delete_task()
        output = capsys.readouterr().out
        assert "Task deleted successfully" in output

        # Verify empty after delete
        menu._handle_view_tasks()
        output = capsys.readouterr().out
        assert "No tasks found." in output


class TestMenuExecute:
    """Tests for the menu execute dispatcher."""

    def test_execute_returns_true_for_operations(self) -> None:
        """Execute returns True for non-exit operations."""
        service = TaskService()
        menu = Menu(service)

        with patch("builtins.input", return_value="Test"):
            result = menu.execute(MenuOption.ADD_TASK)

        assert result is True

    def test_execute_returns_false_for_exit(self) -> None:
        """Execute returns False for exit option."""
        service = TaskService()
        menu = Menu(service)

        result = menu.execute(MenuOption.EXIT)

        assert result is False
