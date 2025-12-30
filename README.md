# Todo In-Memory Python Console App

A simple command-line todo application that stores tasks in memory (no persistence). Users can interact via console inputs to manage tasks.

## Features

- Add tasks with titles and descriptions
- View all tasks with their completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Simple, intuitive command-line interface

## Commands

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

## Installation

1. Clone the repository
2. Make sure you have Python 3.12+ installed
3. Run the application with: `python -m src.todo.main`

## Architecture

The application follows a simple architecture with two main components:

- `TodoManager` class: Handles all task operations (add, update, delete, mark)
- `main` module: Handles CLI interface and command routing

## Development

This project was developed following the specification-driven development approach with:

- Feature specification
- Implementation plan
- Task breakdown
- Implementation following constitution principles

## Constitution Principles Followed

- Code Quality: Adheres to PEP 8, uses meaningful variable names, docstrings, and type hints
- User Experience Consistency: Consistent command formats and status indicators
- Performance Requirements: O(1) or O(n) operations
- Modularity and Structure: Proper Python package structure
- Error Handling: Graceful handling of invalid inputs