import tkinter as tk
from tkinter import messagebox, simpledialog
from src.task_manager import TaskManager

class TodoApp:
    def __init__(self, root):
        self.manager = TaskManager()
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("400x450")

        # Title Label
        self.label = tk.Label(root, text="My To-Do List", font=("Arial", 18, "bold"))
        self.label.pack(pady=10)

        # Task Entry
        self.task_entry = tk.Entry(root, width=30, font=("Arial", 12))
        self.task_entry.pack(pady=5)

        # Add Task Button
        self.add_button = tk.Button(root, text="Add Task", command=self.add_task, bg="green", fg="white")
        self.add_button.pack(pady=5)

        # Listbox to display tasks
        self.tasks_listbox = tk.Listbox(root, width=40, height=10, font=("Arial", 10))
        self.tasks_listbox.pack(pady=10)

        # Buttons Frame
        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(pady=10)

        self.complete_button = tk.Button(self.buttons_frame, text="Mark Completed", command=self.mark_completed, bg="blue", fg="white")
        self.complete_button.grid(row=0, column=0, padx=5)

        self.update_button = tk.Button(self.buttons_frame, text="Update Task", command=self.update_task, bg="orange", fg="white")
        self.update_button.grid(row=0, column=1, padx=5)

        self.delete_button = tk.Button(self.buttons_frame, text="Delete Task", command=self.delete_task, bg="red", fg="white")
        self.delete_button.grid(row=0, column=2, padx=5)

        self.refresh_list()

    def refresh_list(self):
        """Refreshes the listbox with current tasks."""
        self.tasks_listbox.delete(0, tk.END)
        for task in self.manager.get_tasks():
            status = "[x]" if task['completed'] else "[ ]"
            self.tasks_listbox.insert(tk.END, f"{status} {task['title']}")

    def add_task(self):
        task_title = self.task_entry.get()
        if task_title:
            self.manager.add_task(task_title)
            self.task_entry.delete(0, tk.END)
            self.refresh_list()
        else:
            messagebox.showwarning("Warning", "You must enter a task.")

    def delete_task(self):
        try:
            index = self.tasks_listbox.curselection()[0]
            self.manager.delete_task(index)
            self.refresh_list()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete.")

    def mark_completed(self):
        try:
            index = self.tasks_listbox.curselection()[0]
            self.manager.mark_completed(index)
            self.refresh_list()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to mark as completed.")

    def update_task(self):
        try:
            index = self.tasks_listbox.curselection()[0]
            current_title = self.manager.get_tasks()[index]['title']
            new_title = simpledialog.askstring("Update Task", "Edit task title:", initialvalue=current_title)
            if new_title:
                self.manager.update_task(index, new_title)
                self.refresh_list()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to update.")

def run_gui():
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
