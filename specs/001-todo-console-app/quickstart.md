# Quickstart Guide: In-Memory Todo Python Console Application

## Prerequisites
- Python 3.13+ installed
- UV package manager installed

## Setup
1. Clone or create the project directory
2. Navigate to the project root directory
3. Install dependencies: `uv sync` (or `pip install -r requirements.txt` if using pip)

## Project Structure
```
src/
├── models/
│   └── task.py          # Task data model and in-memory storage
├── services/
│   └── task_service.py  # Core task operations (add, update, delete, etc.)
└── cli/
    └── todo_app.py      # Console interface and menu system
```

## Running the Application
1. Navigate to the project root directory
2. Run: `python -m src.cli.todo_app` or `python src/cli/todo_app.py`

## Basic Usage
1. The application will display a menu with options:
   - Add a new task
   - View all tasks
   - Update a task
   - Delete a task
   - Mark task as complete/incomplete
   - Exit the application

2. Follow the on-screen prompts to interact with the application

## Key Features
- Tasks are stored in memory only (no persistence)
- Unique IDs are auto-generated for each task
- Input validation prevents crashes
- Clear error messages for invalid operations
- Console menu loops until explicit exit