# Research: Todo In-Memory Python Console App

## Decision: Technology Stack
**Rationale**: Using Python 3.x with no external dependencies to keep the application simple and lightweight. Pure Python implementation ensures cross-platform compatibility without requiring additional packages.

## Decision: Architecture Pattern
**Rationale**: Using a TodoManager class to encapsulate all task-related operations follows the principle of separation of concerns. The main.py file will handle CLI interaction separately.

## Decision: Data Structure
**Rationale**: Using a list of dictionaries to store tasks in memory provides a simple, efficient structure that meets the requirements. Each task is represented as {'id': int, 'title': str, 'desc': str, 'complete': bool}.

## Decision: Command Parsing
**Rationale**: Implementing a simple command parser that splits user input will handle all required operations (add, list, update, delete, mark, unmark, quit) efficiently.

## Decision: Error Handling
**Rationale**: Using try-except blocks for value errors and checking ID existence before operations will ensure graceful handling of invalid inputs as required by the constitution.

## Alternatives Considered
- Using a database vs. in-memory storage: Chose in-memory to match requirements
- Different data structures: Considered classes vs. dictionaries for tasks; chose dictionaries for simplicity
- Different CLI frameworks: Chose simple input parsing over complex frameworks for this simple application