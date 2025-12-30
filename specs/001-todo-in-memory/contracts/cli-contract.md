# CLI Contract: Todo In-Memory Python Console App

## Command Interface Specification

This document specifies the command-line interface for the todo application.

### Command Format
```
command [arguments...]
```

### Available Commands

#### 1. Add Task
- **Command**: `add`
- **Arguments**: `<title>` `<description>`
- **Description**: Creates a new task with the given title and description
- **Success Response**: "Task {id} added successfully: [ ] {title} - {description}"
- **Error Response**: "Error: Title cannot be empty" (if title is missing)

#### 2. List Tasks
- **Command**: `list`
- **Arguments**: None
- **Description**: Displays all tasks with their IDs, titles, descriptions, and completion status
- **Success Response**: Formatted list of tasks, or "No tasks found" if empty
- **Error Response**: None

#### 3. Update Task
- **Command**: `update`
- **Arguments**: `<id>` `<new_title>` `<new_description>`
- **Description**: Updates the title and description of a task by its ID
- **Success Response**: "Task {id} updated successfully"
- **Error Response**: "Error: Task with ID {id} not found" (if ID doesn't exist)

#### 4. Delete Task
- **Command**: `delete`
- **Arguments**: `<id>`
- **Description**: Removes a task by its ID
- **Success Response**: "Task {id} deleted successfully"
- **Error Response**: "Error: Task with ID {id} not found" (if ID doesn't exist)

#### 5. Mark Task Complete
- **Command**: `mark`
- **Arguments**: `<id>`
- **Description**: Marks a task as complete
- **Success Response**: "Task {id} marked as complete"
- **Error Response**: "Error: Task with ID {id} not found" (if ID doesn't exist)

#### 6. Mark Task Incomplete
- **Command**: `unmark`
- **Arguments**: `<id>`
- **Description**: Marks a task as incomplete
- **Success Response**: "Task {id} marked as incomplete"
- **Error Response**: "Error: Task with ID {id} not found" (if ID doesn't exist)

#### 7. Quit Application
- **Command**: `quit`
- **Arguments**: None
- **Description**: Exits the application
- **Success Response**: "Goodbye!" followed by application exit
- **Error Response**: None

### Error Handling
- All commands that require an ID will return an error if the ID doesn't exist
- Commands with insufficient arguments will return an appropriate error message
- Invalid commands will return "Unknown command: {command}. Type 'help' for available commands." (Note: help command is not in original requirements but would be useful)

### Input/Output Format
- Input: Command line arguments provided by user
- Output: Plain text messages to stdout
- Errors: Plain text error messages to stdout