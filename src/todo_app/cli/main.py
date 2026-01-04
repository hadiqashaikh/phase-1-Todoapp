"""
Main CLI interface for the todo application.
This module implements the command-line interface with menu system and command handlers.
"""

import sys
from typing import Optional
from ..services.todo_service import TodoService
from ..utils.display import print_menu, print_help, format_task_list
from ..utils.validation import validate_task_description, validate_task_index


class TodoCLI:
    """
    Command-line interface for the todo application.
    """

    def __init__(self):
        """Initialize the CLI with a todo service."""
        self.service = TodoService()
        self.running = True

    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the Todo Application!")
        while self.running:
            print_menu()
            choice = input("Enter your choice: ").strip().lower()

            if choice == '1' or choice.startswith('add'):
                self.handle_add_command(choice)
            elif choice == '2' or choice == 'view':
                self.handle_view_command()
            elif choice == '3' or choice.startswith('update'):
                self.handle_update_command(choice)
            elif choice == '4' or choice.startswith('complete'):
                self.handle_complete_command(choice)
            elif choice == '5' or choice.startswith('delete'):
                self.handle_delete_command(choice)
            elif choice == '6' or choice == 'help':
                self.handle_help_command()
            elif choice == '7' or choice in ['exit', 'quit']:
                self.handle_exit_command()
            else:
                print("Invalid choice. Please try again.")

    def handle_add_command(self, choice: str):
        """Handle the add task command."""
        # If the command is just 'add', ask for description
        if choice == '1' or choice == 'add':
            description = input("Enter task description: ").strip()
        else:
            # Extract description from command like "add 'task description'"
            description = self._extract_description_from_command(choice, 'add')

        if not description:
            print("Error: Task description cannot be empty.")
            return

        if not validate_task_description(description):
            print("Error: Task description must be a non-empty string.")
            return

        try:
            task = self.service.add_task(description)
            print(f"Task added: {task}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_command(self):
        """Handle the view tasks command."""
        tasks = self.service.get_all_tasks()
        formatted_tasks = format_task_list(tasks)
        print("\nYour Tasks:")
        print(formatted_tasks)

    def handle_update_command(self, choice: str):
        """Handle the update task command."""
        # Handle both menu selection and direct command
        if choice == '3':
            # Menu selection - ask for index and description
            try:
                index_input = input("Enter task number to update: ").strip()
                index = int(index_input)
                description = input("Enter new description: ").strip()
            except ValueError:
                print("Error: Task number must be a valid integer.")
                return
        else:
            # Direct command like "update 1 'new description'"
            parts = choice.split(maxsplit=2)
            if len(parts) < 3:
                print("Usage: update <index> <new_description>")
                return
            try:
                index = int(parts[1])
                description = parts[2].strip().strip('"\'')
            except ValueError:
                print("Error: Task number must be a valid integer.")
                return

        if not validate_task_description(description):
            print("Error: Task description must be a non-empty string.")
            return

        try:
            # Validate index before attempting update
            is_valid, parsed_index = validate_task_index(str(index), len(self.service.get_all_tasks()))
            if not is_valid:
                print(f"Error: Invalid task number. Please enter a number between 1 and {len(self.service.get_all_tasks())}.")
                return

            task = self.service.update_task_description(parsed_index, description)
            print(f"Task updated: {task}")
        except IndexError as e:
            print(f"Error: {e}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_complete_command(self, choice: str):
        """Handle the mark complete command."""
        # Handle both menu selection and direct command
        if choice == '4':
            # Menu selection - ask for index
            try:
                index_input = input("Enter task number to mark complete: ").strip()
                index = int(index_input)
            except ValueError:
                print("Error: Task number must be a valid integer.")
                return
        else:
            # Direct command like "complete 1"
            parts = choice.split(maxsplit=1)
            if len(parts) < 2:
                print("Usage: complete <index>")
                return
            try:
                index = int(parts[1])
            except ValueError:
                print("Error: Task number must be a valid integer.")
                return

        try:
            # Validate index before attempting to mark complete
            is_valid, parsed_index = validate_task_index(str(index), len(self.service.get_all_tasks()))
            if not is_valid:
                print(f"Error: Invalid task number. Please enter a number between 1 and {len(self.service.get_all_tasks())}.")
                return

            task = self.service.mark_task_complete(parsed_index)
            print(f"Task marked complete: {task}")
        except IndexError as e:
            print(f"Error: {e}")

    def handle_delete_command(self, choice: str):
        """Handle the delete task command."""
        # Handle both menu selection and direct command
        if choice == '5':
            # Menu selection - ask for index
            try:
                index_input = input("Enter task number to delete: ").strip()
                index = int(index_input)
            except ValueError:
                print("Error: Task number must be a valid integer.")
                return
        else:
            # Direct command like "delete 1"
            parts = choice.split(maxsplit=1)
            if len(parts) < 2:
                print("Usage: delete <index>")
                return
            try:
                index = int(parts[1])
            except ValueError:
                print("Error: Task number must be a valid integer.")
                return

        try:
            # Validate index before attempting to delete
            is_valid, parsed_index = validate_task_index(str(index), len(self.service.get_all_tasks()))
            if not is_valid:
                print(f"Error: Invalid task number. Please enter a number between 1 and {len(self.service.get_all_tasks())}.")
                return

            task = self.service.delete_task(parsed_index)
            print(f"Task deleted: {task}")
        except IndexError as e:
            print(f"Error: {e}")

    def handle_help_command(self):
        """Handle the help command."""
        print_help()

    def handle_exit_command(self):
        """Handle the exit command."""
        print("Thank you for using the Todo Application. Goodbye!")
        self.running = False

    def _extract_description_from_command(self, command: str, command_type: str) -> Optional[str]:
        """
        Extract description from commands like "add 'description'" or "add description".

        Args:
            command (str): The full command string
            command_type (str): The command type (e.g., 'add', 'update')

        Returns:
            Optional[str]: The extracted description or None if not found
        """
        # Remove the command type from the beginning
        if command.startswith(command_type):
            remaining = command[len(command_type):].strip()
            # If it starts with quotes, extract the quoted content
            if remaining.startswith('"') and remaining.endswith('"') and len(remaining) > 1:
                return remaining[1:-1]  # Remove surrounding quotes
            elif remaining.startswith("'") and remaining.endswith("'") and len(remaining) > 1:
                return remaining[1:-1]  # Remove surrounding quotes
            else:
                # Just return the remaining text as description
                return remaining.strip()
        return None


def main():
    """Main entry point for the CLI application."""
    cli = TodoCLI()
    try:
        cli.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()