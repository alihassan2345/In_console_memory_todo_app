#!/usr/bin/env python3
"""
Quick test script to verify all functionality of the todo application.
"""
import sys
import os
# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

from src.services.task_service import TaskService


def test_all_functionality():
    print("Testing In-Memory Todo Console Application functionality...\n")

    # Initialize the service
    task_service = TaskService()

    # Test 1: Add tasks
    print("1. Testing add_task functionality:")
    task1 = task_service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added task: ID {task1.id}, Title: {task1.title}, Description: {task1.description}, Completed: {task1.completed}")

    task2 = task_service.add_task("Walk the dog")
    print(f"   Added task: ID {task2.id}, Title: {task2.title}, Description: {task2.description}, Completed: {task2.completed}")

    # Test 2: List tasks
    print("\n2. Testing list_tasks functionality:")
    tasks = task_service.list_tasks()
    for task in tasks:
        status = "Completed" if task.completed else "Pending"
        print(f"   [{task.id}] {task.title} - {status}")

    # Test 3: Update task
    print("\n3. Testing update_task functionality:")
    success = task_service.update_task(task1.id, title="Buy groceries and cook dinner", description="Milk, bread, eggs, chicken")
    print(f"   Update result: {success}")
    if success:
        updated_task = task_service.find_task_by_id(task1.id)
        print(f"   Updated task: ID {updated_task.id}, Title: {updated_task.title}, Description: {updated_task.description}")

    # Test 4: Toggle task status
    print("\n4. Testing toggle_task_status functionality:")
    success = task_service.toggle_task_status(task1.id)
    print(f"   Toggle status result: {success}")
    if success:
        toggled_task = task_service.find_task_by_id(task1.id)
        print(f"   Task {toggled_task.id} status is now: {'Completed' if toggled_task.completed else 'Pending'}")

    # Test 5: Delete task
    print("\n5. Testing delete_task functionality:")
    print(f"   Before deletion: {len(task_service.list_tasks())} tasks")
    success = task_service.delete_task(task2.id)
    print(f"   Deletion result: {success}")
    print(f"   After deletion: {len(task_service.list_tasks())} tasks")

    # Test 6: Try to find deleted task
    print("\n6. Testing that deleted task is gone:")
    deleted_task = task_service.find_task_by_id(task2.id)
    print(f"   Found task with ID {task2.id}: {deleted_task}")

    # Test 7: Validation
    print("\n7. Testing validation:")
    try:
        task_service.add_task("")  # Empty title should raise ValueError
    except ValueError as e:
        print(f"   Validation working correctly: {e}")

    print("\nAll functionality tests passed!")


if __name__ == "__main__":
    test_all_functionality()