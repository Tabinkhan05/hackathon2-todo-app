# Quickstart Guide: Todo In-Memory Python Console App

## Getting Started

1. Ensure you have Python 3.12+ installed on your system
2. Navigate to the project directory
3. Run the application with: `python -m src.todo.main`

## Available Commands

- `add <title> <description>` - Add a new task with the given title and description
- `list` - Display all tasks with their IDs, titles, descriptions, and completion status
- `update <id> <new_title> <new_description>` - Update the title and description of a task by ID
- `delete <id>` - Remove a task by its ID
- `mark <id>` - Mark a task as complete ([x])
- `unmark <id>` - Mark a task as incomplete ([ ])
- `quit` - Exit the application

## Example Usage

```
> add Buy groceries Shopping for dinner ingredients
Task 1 added successfully: [ ] Buy groceries - Shopping for dinner ingredients

> add Complete project Finish the specification document
Task 2 added successfully: [ ] Complete project - Finish the specification document

> list
1. [ ] Buy groceries - Shopping for dinner ingredients
2. [x] Complete project - Finish the specification document

> mark 2
Task 2 marked as complete

> list
1. [ ] Buy groceries - Shopping for dinner ingredients
2. [x] Complete project - Finish the specification document

> quit
Goodbye!
```

## Error Handling

- If you enter an invalid command, you'll see a helpful error message
- If you try to operate on a non-existent task ID, you'll receive an appropriate error message
- The application will continue running after errors, allowing you to try again