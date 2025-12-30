"""
Test script to verify the TodoManager functionality
"""
from src.todo.manager import TodoManager

def test_todo_manager():
    # Create a new manager
    manager = TodoManager()
    
    # Test adding a task
    task1 = manager.add_task("Buy groceries", "Shopping for dinner ingredients")
    print(f"Added task: {task1}")
    
    # Verify the task was added
    tasks = manager.get_tasks()
    print(f"All tasks: {tasks}")
    
    # Test updating a task
    update_result = manager.update_task(1, "Buy dinner ingredients", "Shopping for tonight's dinner")
    print(f"Update result: {update_result}")
    
    # Verify the update
    tasks = manager.get_tasks()
    print(f"Tasks after update: {tasks}")
    
    # Test marking as complete
    mark_result = manager.mark_complete(1)
    print(f"Mark complete result: {mark_result}")
    
    # Verify the status change
    tasks = manager.get_tasks()
    print(f"Tasks after marking complete: {tasks}")
    
    # Test marking as incomplete
    mark_result = manager.mark_incomplete(1)
    print(f"Mark incomplete result: {mark_result}")
    
    # Verify the status change
    tasks = manager.get_tasks()
    print(f"Tasks after marking incomplete: {tasks}")
    
    # Test deleting a task
    delete_result = manager.delete_task(1)
    print(f"Delete result: {delete_result}")
    
    # Verify the deletion
    tasks = manager.get_tasks()
    print(f"Tasks after deletion: {tasks}")

if __name__ == "__main__":
    test_todo_manager()