# To-Do List Application

A beginner-friendly To-Do List application built with Python. This project includes both a Command-Line Interface (CLI) and a Graphical User Interface (GUI) using Tkinter.

## Features
- **Add Tasks**: Create new tasks easily.
- **View Tasks**: See all your tasks in a list.
- **Update Tasks**: Edit the title of existing tasks.
- **Delete Tasks**: Remove tasks you no longer need.
- **Mark Completed**: Track your progress by marking tasks as done.
- **Auto-Save**: Tasks are automatically saved to `data/tasks.json`.

## Requirements
- Python 3.x installed on your system.
- No external libraries required (uses standard `json`, `os`, and `tkinter`).

## Installation
1. **Clone or Download** this repository.
2. Navigate to the project folder:
   ```bash
   cd todo_project
   ```

## How to Run

### Command-Line Version
Run the following command in your terminal:
```bash
python main_cli.py
```
Follow the on-screen menu to manage your tasks.

### GUI Version
Run the following command to open the graphical interface:
```bash
python main_gui.py
```
Use the buttons and input fields to interact with your to-do list.

## Project Structure
```
todo_project/
├── data/
│   └── tasks.json      # Stores your tasks
├── src/
│   ├── __init__.py
│   ├── task_manager.py # Logic for managing tasks
│   ├── cli_app.py      # CLI implementation
│   └── gui_app.py      # GUI implementation
├── main_cli.py         # CLI Entry point
├── main_gui.py         # GUI Entry point
├── README.md           # Documentation
└── requirements.txt    # Dependencies
```

## Future Improvements
- Add due dates for tasks.
- Add categories or tags.
- Improve the GUI styling.

## License
This project is open-source and free to use.
