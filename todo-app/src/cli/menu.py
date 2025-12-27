"""CLI menu interface for the todo application.

Provides a text-based menu interface for interacting with the task service.
"""

from enum import Enum

from src.exceptions import TaskNotFoundError, ValidationError
from src.services.task_service import TaskService


class MenuOption(Enum):
    """Available menu options for the todo application."""

    ADD_TASK = 1
    VIEW_TASKS = 2
    UPDATE_TASK = 3
    DELETE_TASK = 4
    MARK_COMPLETE = 5
    MARK_INCOMPLETE = 6
    EXIT = 7


class Menu:
    """Text-based menu interface for task management.

    Handles user input, displays menus and task lists, and delegates
    operations to the TaskService.

    Attributes:
        _service: The TaskService instance for task operations.
    """

    def __init__(self, service: TaskService) -> None:
        """Initialize the menu with a task service.

        Args:
            service: The TaskService to use for operations.
        """
        self._service = service

    def display(self) -> None:
        """Display the main menu options."""
        print("\nMain Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("6. Mark Incomplete")
        print("7. Exit")
        print()

    def get_choice(self) -> MenuOption | None:
        """Get the user's menu choice.

        Returns:
            The selected MenuOption, or None if invalid input.
        """
        try:
            choice_str = input("Select option: ").strip()
            choice_num = int(choice_str)
            return MenuOption(choice_num)
        except (ValueError, KeyError):
            return None

    def _get_task_id(self, prompt: str = "Enter task ID: ") -> int | None:
        """Get a task ID from user input.

        Args:
            prompt: The prompt to display to the user.

        Returns:
            The task ID as an integer, or None if invalid input.
        """
        try:
            id_str = input(prompt).strip()
            task_id = int(id_str)
            if task_id < 1:
                print("Invalid ID format. Please enter a positive number.")
                return None
            return task_id
        except ValueError:
            print("Invalid ID format. Please enter a number.")
            return None

    def _get_title(self, prompt: str = "Enter task title: ") -> str:
        """Get a task title from user input.

        Args:
            prompt: The prompt to display to the user.

        Returns:
            The entered title string.
        """
        return input(prompt)

    def _display_tasks(self) -> None:
        """Display all tasks in a formatted list."""
        tasks = self._service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print("\nTasks:")
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            print(f"[{task.id}] {status} {task.title}")

    def _handle_add_task(self) -> None:
        """Handle the add task operation."""
        title = self._get_title()
        try:
            task = self._service.add_task(title)
            print(f"Task added successfully (ID: {task.id})")
        except ValidationError as e:
            print(str(e))

    def _handle_view_tasks(self) -> None:
        """Handle the view tasks operation."""
        self._display_tasks()

    def _handle_update_task(self) -> None:
        """Handle the update task operation."""
        task_id = self._get_task_id("Enter task ID to update: ")
        if task_id is None:
            return

        title = self._get_title("Enter new title: ")
        try:
            self._service.update_task(task_id, title)
            print("Task updated successfully")
        except TaskNotFoundError as e:
            print(str(e))
        except ValidationError as e:
            print(str(e))

    def _handle_delete_task(self) -> None:
        """Handle the delete task operation."""
        task_id = self._get_task_id("Enter task ID to delete: ")
        if task_id is None:
            return

        try:
            self._service.delete_task(task_id)
            print("Task deleted successfully")
        except TaskNotFoundError as e:
            print(str(e))

    def _handle_mark_complete(self) -> None:
        """Handle the mark complete operation."""
        task_id = self._get_task_id("Enter task ID: ")
        if task_id is None:
            return

        try:
            self._service.mark_complete(task_id)
            print("Task marked as complete")
        except TaskNotFoundError as e:
            print(str(e))

    def _handle_mark_incomplete(self) -> None:
        """Handle the mark incomplete operation."""
        task_id = self._get_task_id("Enter task ID: ")
        if task_id is None:
            return

        try:
            self._service.mark_incomplete(task_id)
            print("Task marked as incomplete")
        except TaskNotFoundError as e:
            print(str(e))

    def execute(self, choice: MenuOption) -> bool:
        """Execute the selected menu option.

        Args:
            choice: The menu option to execute.

        Returns:
            True if the application should continue, False if exiting.
        """
        match choice:
            case MenuOption.ADD_TASK:
                self._handle_add_task()
            case MenuOption.VIEW_TASKS:
                self._handle_view_tasks()
            case MenuOption.UPDATE_TASK:
                self._handle_update_task()
            case MenuOption.DELETE_TASK:
                self._handle_delete_task()
            case MenuOption.MARK_COMPLETE:
                self._handle_mark_complete()
            case MenuOption.MARK_INCOMPLETE:
                self._handle_mark_incomplete()
            case MenuOption.EXIT:
                return False

        return True
