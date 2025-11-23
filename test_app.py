from src.task_manager import TaskManager
import os

def test_logic():
    print("Testing TaskManager...")
    # Ensure clean slate
    if os.path.exists('data/tasks.json'):
        os.remove('data/tasks.json')
    
    manager = TaskManager()
    
    # Test Add
    manager.add_task("Test Task 1")
    tasks = manager.get_tasks()
    assert len(tasks) == 1
    assert tasks[0]['title'] == "Test Task 1"
    print("Add Task: PASS")
    
    # Test Update
    manager.update_task(0, "Updated Task 1")
    tasks = manager.get_tasks()
    assert tasks[0]['title'] == "Updated Task 1"
    print("Update Task: PASS")
    
    # Test Complete
    manager.mark_completed(0)
    tasks = manager.get_tasks()
    assert tasks[0]['completed'] == True
    print("Mark Completed: PASS")
    
    # Test Delete
    manager.delete_task(0)
    tasks = manager.get_tasks()
    assert len(tasks) == 0
    print("Delete Task: PASS")
    
    print("All tests passed!")

if __name__ == "__main__":
    test_logic()
