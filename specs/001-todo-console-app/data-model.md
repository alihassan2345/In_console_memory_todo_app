# Data Model: In-Memory Todo Python Console Application

## Task Entity

### Fields
- **id**: (int) Auto-generated unique identifier for the task during runtime
- **title**: (str) Title of the task (required)
- **description**: (str) Optional description of the task (can be empty)
- **completed**: (bool) Status indicating if the task is completed (default: False)

### Validation Rules
- **id**: Must be unique within the current session
- **title**: Must be a non-empty string (validation: len > 0)
- **description**: Can be empty, but if provided must be a string
- **completed**: Boolean value only (True/False)

### State Transitions
- **Pending → Completed**: When user marks task as complete
- **Completed → Pending**: When user marks task as incomplete

## Task List Collection

### Structure
- **tasks**: (list) In-memory collection of Task entities
- **next_id**: (int) Counter to ensure unique ID generation

### Operations
- **Add**: Append new task to the list
- **Update**: Modify existing task by ID
- **Delete**: Remove task by ID
- **Find**: Retrieve task by ID
- **List**: Return all tasks in the collection

### Constraints
- All data exists only in runtime memory
- No persistence to files or external storage
- IDs are sequential integers starting from 1
- Maximum recommended size: 1000 tasks (to maintain performance)