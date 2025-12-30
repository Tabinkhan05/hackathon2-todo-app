"""
TodoManager class to handle all task operations for the in-memory todo application.
"""

from typing import List, Dict, Optional


class TodoManager:
    """
    Manages tasks in memory with operations to add, update, delete, and mark tasks.
    """
    
    def __init__(self):
        """
        Initialize the TodoManager with an empty list of tasks and an ID counter.
        """
        self.tasks: List[Dict] = []
        self.id_counter: int = 1
    
    def add_task(self, title: str, description: str = "") -> Dict:
        """
        Add a new task with the given title and description.
        
        Args:
            title: The title of the task
            description: The description of the task (optional)
            
        Returns:
            The created task dictionary
        """
        if not title:
            raise ValueError("Title cannot be empty")
        
        task = {
            'id': self.id_counter,
            'title': title,
            'desc': description,
            'complete': False
        }
        
        self.tasks.append(task)
        task_id = self.id_counter
        self.id_counter += 1
        
        return task
    
    def get_tasks(self) -> List[Dict]:
        """
        Get all tasks.
        
        Returns:
            List of all task dictionaries
        """
        return self.tasks
    
    def update_task(self, task_id: int, title: str, description: str) -> bool:
        """
        Update a task with the given ID.
        
        Args:
            task_id: The ID of the task to update
            title: The new title
            description: The new description
            
        Returns:
            True if the task was updated, False if the task was not found
        """
        if not title:
            raise ValueError("Title cannot be empty")
        
        for task in self.tasks:
            if task['id'] == task_id:
                task['title'] = title
                task['desc'] = description
                return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task with the given ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if the task was not found
        """
        for i, task in enumerate(self.tasks):
            if task['id'] == task_id:
                del self.tasks[i]
                return True
        return False
    
    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id: The ID of the task to mark complete
            
        Returns:
            True if the task was marked complete, False if the task was not found
        """
        for task in self.tasks:
            if task['id'] == task_id:
                task['complete'] = True
                return True
        return False
    
    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark incomplete
            
        Returns:
            True if the task was marked incomplete, False if the task was not found
        """
        for task in self.tasks:
            if task['id'] == task_id:
                task['complete'] = False
                return True
        return False
    
    def get_task_by_id(self, task_id: int) -> Optional[Dict]:
        """
        Get a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The task dictionary if found, None otherwise
        """
        for task in self.tasks:
            if task['id'] == task_id:
                return task
        return None