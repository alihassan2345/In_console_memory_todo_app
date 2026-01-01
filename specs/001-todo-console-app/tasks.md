---
description: "Task list for In-Memory Todo Python Console Application implementation"
---

# Tasks: In-Memory Todo Python Console Application

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Initialize Python 3.13+ project with pyproject.toml
- [x] T003 [P] Create directory structure: src/models/, src/services/, src/cli/

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/models/task.py
- [x] T005 Create in-memory task storage in src/models/task.py
- [x] T006 Create TaskService base structure in src/services/task_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add a new task with a title and description, generating a unique ID and setting status to "Pending"

**Independent Test**: Can be fully tested by adding a new task through the console interface and verifying it appears in the task list with a unique ID and "Pending" status

### Implementation for User Story 1

- [x] T007 [US1] Implement add_task function in src/services/task_service.py
- [x] T008 [US1] Add unique ID generation logic in src/models/task.py
- [x] T009 [US1] Add input validation for title in src/services/task_service.py
- [x] T010 [US1] Create basic console menu in src/cli/todo_app.py
- [x] T011 [US1] Connect add task menu option to service function in src/cli/todo_app.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Allow users to view all tasks with their ID, title, description, and completion status

**Independent Test**: Can be fully tested by adding multiple tasks and then viewing the complete task list to verify all tasks are displayed with their ID, title, description, and status

### Implementation for User Story 2

- [x] T012 [US2] Implement list_tasks function in src/services/task_service.py
- [x] T013 [US2] Add view tasks menu option in src/cli/todo_app.py
- [x] T014 [US2] Connect view tasks menu option to service function in src/cli/todo_app.py
- [x] T015 [US2] Format task display output in src/cli/todo_app.py
- [x] T016 [US2] Handle empty task list case in src/services/task_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Allow users to update an existing task's title or description by ID

**Independent Test**: Can be fully tested by updating a task's details and then viewing the task list to verify the changes were applied correctly

### Implementation for User Story 3

- [x] T017 [US3] Implement update_task function in src/services/task_service.py
- [x] T018 [US3] Add update task menu option in src/cli/todo_app.py
- [x] T019 [US3] Connect update task menu option to service function in src/cli/todo_app.py
- [x] T020 [US3] Add ID validation logic in src/services/task_service.py
- [x] T021 [US3] Add clear error message for invalid IDs in src/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: User Story 4 - Delete a Task (Priority: P2)

**Goal**: Allow users to delete a task by ID

**Independent Test**: Can be fully tested by deleting a task and then viewing the task list to verify the task is no longer present

### Implementation for User Story 4

- [x] T022 [US4] Implement delete_task function in src/services/task_service.py
- [x] T023 [US4] Add delete task menu option in src/cli/todo_app.py
- [x] T024 [US4] Connect delete task menu option to service function in src/cli/todo_app.py
- [x] T025 [US4] Add confirmation prompt for deletion in src/cli/todo_app.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Allow users to mark a task as complete or incomplete by ID

**Independent Test**: Can be fully tested by marking a task as complete/incomplete and then viewing the task list to verify the status has changed

### Implementation for User Story 5

- [x] T026 [US5] Implement toggle_task_status function in src/services/task_service.py
- [x] T027 [US5] Add mark complete menu option in src/cli/todo_app.py
- [x] T028 [US5] Connect mark complete menu option to service function in src/cli/todo_app.py
- [x] T029 [US5] Add input validation for task status in src/services/task_service.py
- [x] T030 [US5] Add status display indicators in task listing in src/cli/todo_app.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T031 [P] Add user input validation across all menu options in src/cli/todo_app.py
- [x] T032 [P] Add error handling for invalid user inputs in src/cli/todo_app.py
- [x] T033 Add main application loop in src/cli/todo_app.py
- [x] T034 [P] Add docstrings to all functions in src/models/task.py, src/services/task_service.py, src/cli/todo_app.py
- [x] T035 Create README.md with setup and run instructions
- [x] T036 Run manual verification of all user flows

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Implement add_task function in src/services/task_service.py"
Task: "Create basic console menu in src/cli/todo_app.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence