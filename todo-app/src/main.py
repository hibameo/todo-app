"""Main entry point for the todo application.

Initializes the application and runs the main menu loop.
"""

from src.cli.menu import Menu, MenuOption
from src.services.task_service import TaskService


def run() -> None:
    """Run the todo application.

    Initializes the task service and menu, then enters the main loop
    until the user chooses to exit or interrupts with Ctrl+C.
    """
    service = TaskService()
    menu = Menu(service)

    print("=== Todo Application ===")

    while True:
        try:
            menu.display()
            choice = menu.get_choice()

            if choice is None:
                print("Invalid option. Please try again.")
                continue

            if choice == MenuOption.EXIT:
                print("Goodbye!")
                break

            menu.execute(choice)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    run()
