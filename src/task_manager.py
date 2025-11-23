import json
import os

class TaskManager:
    """
    A class to manage tasks: add, view, update, delete, mark complete, and save/load.
    """

    def __init__(self, filename='data/tasks.json'):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        """Loads tasks from the JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    self.tasks = json.load(file)
            except (json.JSONDecodeError, IOError):
                self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        """Saves the current list of tasks to the JSON file."""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.tasks, file, indent=4)
        except IOError as e:
            print(f"Error saving tasks: {e}")

    def add_task(self, title):
        """Adds a new task with the given title."""
        task = {
            "title": title,
            "completed": False
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"Task '{title}' added.")

    def get_tasks(self):
        """Returns the list of tasks."""
        return self.tasks

    def update_task(self, index, new_title):
        """Updates the title of a task at the given index."""
        if 0 <= index < len(self.tasks):
            self.tasks[index]['title'] = new_title
            self.save_tasks()
            print("Task updated.")
            return True
        else:
            print("Invalid task number.")
            return False

    def delete_task(self, index):
        """Deletes the task at the given index."""
        if 0 <= index < len(self.tasks):
            removed_task = self.tasks.pop(index)
            self.save_tasks()
            print(f"Task '{removed_task['title']}' deleted.")
            return True
        else:
            print("Invalid task number.")
            return False

    def mark_completed(self, index):
        """Marks the task at the given index as completed."""
        if 0 <= index < len(self.tasks):
            self.tasks[index]['completed'] = True
            self.save_tasks()
            print("Task marked as completed.")
            return True
        else:
            print("Invalid task number.")
            return False
