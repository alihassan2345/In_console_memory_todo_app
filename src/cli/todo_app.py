"""
Console application for the In-Memory Todo Console Application.

This module provides the command-line interface for the todo application.
"""
import sys
import os
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.task_service import TaskService


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("\n" + "="*40)
    print("         TODO APPLICATION")
    print("="*40)
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Mark task as complete/incomplete")
    print("6. Exit")
    print("-"*40)


def get_user_choice() -> str:
    """
    Get and validate user's menu choice.

    Returns:
        str: The user's choice as a string
    """
    try:
        choice = input("Enter your choice (1-6): ").strip()
        # Validate the choice is a number between 1-6
        if choice in ["1", "2", "3", "4", "5", "6"]:
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            return get_user_choice()  # Recursive call to get valid input
    except (EOFError, KeyboardInterrupt):
        print("\nApplication interrupted. Exiting...")
        return "6"  # Return exit option


def get_task_id() -> int:
    """
    Get and validate task ID from user input.

    Returns:
        int: The validated task ID
    """
    try:
        task_id_input = input("Enter task ID: ").strip()
        task_id = int(task_id_input)
        if task_id <= 0:
            print("Task ID must be a positive number.")
            return get_task_id()
        return task_id
    except ValueError:
        print("Please enter a valid number for the task ID.")
        return get_task_id()  # Recursive call to get valid input


def main():
    """
    Main function to run the todo application.
    """
    task_service = TaskService()
    print("Welcome to the In-Memory Todo Console Application!")

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == "1":
            print("\nAdding a new task...")
            # Placeholder for add task functionality
            title = input("Enter task title: ")
            description = input("Enter task description (optional): ")
            try:
                task = task_service.add_task(title, description)
                print(f"Task added successfully with ID: {task.id}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == "2":
            print("\nViewing all tasks...")
            tasks = task_service.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for task in tasks:
                    status = "Completed" if task.completed else "Pending"
                    print(f"[{task.id}] {task.title} - {status}")
                    print(f"    Description: {task.description or 'No description'}")
                    print()
        elif choice == "3":
            print("\nUpdating a task...")
            task_id = get_task_id()
            try:
                print("Leave blank to keep current value")
                new_title = input(f"Enter new title (current: {task_service.find_task_by_id(task_id).title if task_service.find_task_by_id(task_id) else 'N/A'}): ")
                new_description = input(f"Enter new description (current: {task_service.find_task_by_id(task_id).description if task_service.find_task_by_id(task_id) else 'N/A'}): ")

                # Prepare parameters for update
                update_params = {}
                if new_title.strip():
                    update_params['title'] = new_title
                if new_description.strip():
                    update_params['description'] = new_description

                if update_params:
                    success = task_service.update_task(task_id, **update_params)
                    if success:
                        print("Task updated successfully!")
                    else:
                        print(f"Error: Task with ID {task_id} not found.")
                else:
                    print("No changes were made.")
            except ValueError as e:
                print(f"Error: {e}")
            except AttributeError:
                print(f"Error: Task with ID {task_id} not found.")
        elif choice == "4":
            print("\nDeleting a task...")
            task_id = get_task_id()
            success = task_service.delete_task(task_id)
            if success:
                print(f"Task with ID {task_id} deleted successfully!")
            else:
                print(f"Error: Task with ID {task_id} not found.")
        elif choice == "5":
            print("\nMarking task as complete/incomplete...")
            task_id = get_task_id()
            success = task_service.toggle_task_status(task_id)
            if success:
                task = task_service.find_task_by_id(task_id)
                status = "completed" if task.completed else "incomplete"
                print(f"Task with ID {task_id} marked as {status}!")
            else:
                print(f"Error: Task with ID {task_id} not found.")
        elif choice == "6":
            print("Thank you for using the Todo Application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()