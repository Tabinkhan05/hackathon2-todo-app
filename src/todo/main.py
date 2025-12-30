"""
Main module for the Todo In-Memory Python Console App.
Implements the CLI interface and command routing.
"""

from src.todo.manager import TodoManager

import sys


def list_tasks(todo_manager: TodoManager):
    """
    Display all tasks in a formatted list with status indicators.
    
    Args:
        todo_manager: The TodoManager instance to get tasks from
    """
    tasks = todo_manager.get_tasks()
    
    if not tasks:
        print("No tasks found")
        return
    
    for task in tasks:
        status = "[x]" if task['complete'] else "[ ]"
        print(f"{task['id']}. {status} {task['title']} - {task['desc']}")


def parse_command(user_input: str) -> list:
    """
    Parse user input into command and arguments.
    Handles quoted arguments to allow spaces in titles/descriptions.
    
    Args:
        user_input: The raw input string from the user
        
    Returns:
        A list with the command and its arguments
    """
    # Split by spaces, but preserve quoted strings
    parts = []
    current_part = ""
    in_quotes = False
    i = 0
    
    while i < len(user_input):
        char = user_input[i]
        
        if char == '"' or char == "'":
            in_quotes = not in_quotes
        elif char == ' ' and not in_quotes:
            if current_part:
                parts.append(current_part)
                current_part = ""
        else:
            current_part += char
        
        i += 1
    
    # Add the last part if it exists
    if current_part:
        parts.append(current_part)
    
    return parts


def main():
    """
    Main application loop that handles user input and routes commands.
    """
    print("Welcome to the Todo App!")
    print("Available commands: add, list, update, delete, mark, unmark, quit")
    
    todo_manager = TodoManager()
    
    while True:
        try:
            user_input = input("> ").strip()
            
            if not user_input:
                continue
            
            # Parse the command and arguments
            parts = parse_command(user_input)
            command = parts[0].lower() if parts else ""
            
            if command == "quit":
                print("Goodbye!")
                break
            
            elif command == "list":
                list_tasks(todo_manager)
            
            elif command == "add":
                if len(parts) < 2:
                    print("Error: 'add' command requires a title")
                    continue
                
                title = parts[1]
                description = " ".join(parts[2:]) if len(parts) > 2 else ""
                
                try:
                    task = todo_manager.add_task(title, description)
                    status = "[x]" if task['complete'] else "[ ]"
                    print(f"Task {task['id']} added successfully: {status} {task['title']} - {task['desc']}")
                except ValueError as e:
                    print(f"Error: {e}")
            
            elif command == "update":
                if len(parts) < 3:
                    print("Error: 'update' command requires an ID, title, and description")
                    continue
                
                try:
                    task_id = int(parts[1])
                    new_title = parts[2]
                    new_description = " ".join(parts[3:]) if len(parts) > 3 else ""
                    
                    if todo_manager.update_task(task_id, new_title, new_description):
                        print(f"Task {task_id} updated successfully")
                    else:
                        print(f"Error: Task with ID {task_id} not found")
                except ValueError:
                    print("Error: Invalid task ID")
            
            elif command == "delete":
                if len(parts) < 2:
                    print("Error: 'delete' command requires an ID")
                    continue
                
                try:
                    task_id = int(parts[1])
                    
                    if todo_manager.delete_task(task_id):
                        print(f"Task {task_id} deleted successfully")
                    else:
                        print(f"Error: Task with ID {task_id} not found")
                except ValueError:
                    print("Error: Invalid task ID")
            
            elif command == "mark":
                if len(parts) < 2:
                    print("Error: 'mark' command requires an ID")
                    continue
                
                try:
                    task_id = int(parts[1])
                    
                    if todo_manager.mark_complete(task_id):
                        print(f"Task {task_id} marked as complete")
                    else:
                        print(f"Error: Task with ID {task_id} not found")
                except ValueError:
                    print("Error: Invalid task ID")
            
            elif command == "unmark":
                if len(parts) < 2:
                    print("Error: 'unmark' command requires an ID")
                    continue
                
                try:
                    task_id = int(parts[1])
                    
                    if todo_manager.mark_incomplete(task_id):
                        print(f"Task {task_id} marked as incomplete")
                    else:
                        print(f"Error: Task with ID {task_id} not found")
                except ValueError:
                    print("Error: Invalid task ID")
            
            else:
                print(f"Unknown command: {command}. Available commands: add, list, update, delete, mark, unmark, quit")
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()