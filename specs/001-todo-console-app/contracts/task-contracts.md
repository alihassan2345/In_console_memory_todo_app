# API Contracts: In-Memory Todo Python Console Application

## Task Operations

### Add Task
- **Input**: title (str), description (str, optional)
- **Output**: task_id (int)
- **Errors**: Invalid input (empty title)

### View Tasks
- **Input**: None
- **Output**: List of tasks with id, title, description, completed status
- **Errors**: None

### Update Task
- **Input**: task_id (int), title (str, optional), description (str, optional)
- **Output**: Success/failure
- **Errors**: Invalid task_id

### Delete Task
- **Input**: task_id (int)
- **Output**: Success/failure
- **Errors**: Invalid task_id

### Mark Task Complete/Incomplete
- **Input**: task_id (int), completed (bool)
- **Output**: Success/failure
- **Errors**: Invalid task_id