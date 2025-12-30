# Data Model: Todo In-Memory Python Console App

## Task Entity

**Definition**: Represents a single todo item in the system

**Attributes**:
- `id` (integer): Unique identifier for the task, auto-incremented starting from 1
- `title` (string): Title or brief description of the task
- `desc` (string): Detailed description of the task
- `complete` (boolean): Completion status of the task (False = incomplete, True = complete)

**Example**:
```python
{
    'id': 1,
    'title': 'Buy groceries',
    'desc': 'Shopping for dinner ingredients',
    'complete': False
}
```

## Validation Rules

- `id` must be a positive integer
- `title` must be a non-empty string
- `desc` can be an empty string if no description is provided
- `complete` must be a boolean value

## State Transitions

- `complete` transitions from `False` to `True` when task is marked complete
- `complete` transitions from `True` to `False` when task is marked incomplete

## Relationships

- Tasks are stored in a list within the TodoManager class
- Each task has a unique `id` within the collection