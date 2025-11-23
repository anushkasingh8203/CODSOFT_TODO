from src.task_manager import TaskManager

def run_cli():
    manager = TaskManager()
    
    while True:
        print("\n--- To-Do List Application ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Completed")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            title = input("Enter task title: ")
            manager.add_task(title)
        elif choice == '2':
            tasks = manager.get_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\nYour Tasks:")
                for index, task in enumerate(tasks):
                    status = "[x]" if task['completed'] else "[ ]"
                    print(f"{index + 1}. {status} {task['title']}")
        elif choice == '3':
            try:
                index = int(input("Enter task number to update: ")) - 1
                new_title = input("Enter new title: ")
                manager.update_task(index, new_title)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '4':
            try:
                index = int(input("Enter task number to delete: ")) - 1
                manager.delete_task(index)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '5':
            try:
                index = int(input("Enter task number to mark complete: ")) - 1
                manager.mark_completed(index)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '6':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
