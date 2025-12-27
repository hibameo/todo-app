# Feature Specification: Phase I – In-Memory Console Todo Application

**Feature Branch**: `001-phase1-inmemory-console`
**Created**: 2025-12-27
**Status**: Draft
**Input**: User description: "Phase I: In-memory Python console Todo application with basic CRUD operations"

## Overview

Phase I establishes the foundational Todo application as a Python console program with in-memory data storage. This phase validates core task management functionality without persistence complexity.

**Scope Boundary**: This specification covers ONLY Phase I. No databases, files, web frameworks, authentication, or advanced features are permitted.

## User Scenarios & Testing

### User Story 1 - Add a New Task (Priority: P1)

As a user, I want to add a new task to my todo list so that I can track work I need to complete.

**Why this priority**: Adding tasks is the fundamental operation that enables all other functionality. Without task creation, no other features can be validated.

**Independent Test**: Can be fully tested by launching the application, selecting "Add Task", entering a task title, and verifying it appears in the task list.

**Acceptance Scenarios**:

1. **Given** the application is running and displaying the main menu, **When** user selects "Add Task" and enters "Buy groceries", **Then** a new task with title "Buy groceries" is created with status "incomplete" and a unique ID is assigned.

2. **Given** a task list with existing tasks, **When** user adds a new task, **Then** the new task is appended to the list without affecting existing tasks.

3. **Given** the application is prompting for task title, **When** user enters an empty string, **Then** the system displays an error message "Task title cannot be empty" and prompts again.

---

### User Story 2 - View Task List (Priority: P1)

As a user, I want to view all my tasks so that I can see what needs to be done.

**Why this priority**: Viewing tasks is essential for users to understand their workload and is required to validate other operations.

**Independent Test**: Can be fully tested by adding several tasks and verifying they all display correctly with their IDs, titles, and status.

**Acceptance Scenarios**:

1. **Given** a task list containing 3 tasks, **When** user selects "View Tasks", **Then** all 3 tasks are displayed showing ID, title, and completion status for each.

2. **Given** an empty task list, **When** user selects "View Tasks", **Then** the system displays "No tasks found."

3. **Given** tasks with different completion statuses, **When** user views the list, **Then** each task clearly indicates whether it is complete ([X]) or incomplete ([ ]).

---

### User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

**Why this priority**: Status management is core to task tracking but depends on having tasks to modify.

**Independent Test**: Can be fully tested by creating a task, toggling its status, and verifying the status change persists during the session.

**Acceptance Scenarios**:

1. **Given** an incomplete task with ID 1, **When** user selects "Mark Complete" and enters ID 1, **Then** task 1 status changes to complete.

2. **Given** a complete task with ID 2, **When** user selects "Mark Incomplete" and enters ID 2, **Then** task 2 status changes to incomplete.

3. **Given** a task list, **When** user enters a non-existent task ID, **Then** the system displays "Task not found: ID X" where X is the entered ID.

---

### User Story 4 - Update Task (Priority: P2)

As a user, I want to update a task's title so that I can correct mistakes or refine descriptions.

**Why this priority**: Updating tasks allows error correction but is secondary to core add/view/complete functionality.

**Independent Test**: Can be fully tested by creating a task, updating its title, and verifying the new title is displayed.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 and title "Buy groceries", **When** user selects "Update Task", enters ID 1, and enters new title "Buy organic groceries", **Then** task 1 title is changed to "Buy organic groceries".

2. **Given** a task list, **When** user attempts to update a non-existent ID, **Then** the system displays "Task not found: ID X".

3. **Given** an update operation, **When** user enters an empty title, **Then** the system displays "Task title cannot be empty" and the task remains unchanged.

---

### User Story 5 - Delete Task (Priority: P3)

As a user, I want to delete a task so that I can remove items I no longer need to track.

**Why this priority**: Deletion is a destructive operation and is least critical for MVP validation.

**Independent Test**: Can be fully tested by creating a task, deleting it, and verifying it no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** a task with ID 1, **When** user selects "Delete Task" and enters ID 1, **Then** task 1 is removed from the list and subsequent view operations do not show it.

2. **Given** a task list, **When** user attempts to delete a non-existent ID, **Then** the system displays "Task not found: ID X".

3. **Given** deletion of task ID 1, **When** user adds a new task later, **Then** the new task receives a new unique ID (not ID 1).

---

### User Story 6 - Exit Application (Priority: P1)

As a user, I want to exit the application cleanly so that I can end my session.

**Why this priority**: A clean exit mechanism is essential for usability.

**Independent Test**: Can be fully tested by selecting exit and verifying the application terminates without error.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** user selects "Exit", **Then** the application terminates gracefully with a farewell message.

---

### Edge Cases

- **Invalid menu selection**: When user enters an invalid menu option, display "Invalid option. Please try again." and redisplay the menu.
- **Non-numeric ID input**: When user enters non-numeric text for a task ID, display "Invalid ID format. Please enter a number."
- **Very long task title**: Task titles up to 200 characters are accepted; longer titles are truncated with a warning.
- **Keyboard interrupt (Ctrl+C)**: Application handles interrupt gracefully and exits with a message.

## Requirements

### Functional Requirements

- **FR-001**: System MUST provide a text-based menu interface displaying all available operations
- **FR-002**: System MUST allow users to add tasks with a title (1-200 characters)
- **FR-003**: System MUST assign a unique, auto-incrementing integer ID to each new task
- **FR-004**: System MUST display all tasks with ID, title, and completion status
- **FR-005**: System MUST allow users to update a task's title by ID
- **FR-006**: System MUST allow users to delete a task by ID
- **FR-007**: System MUST allow users to toggle task completion status by ID
- **FR-008**: System MUST validate that task IDs exist before update/delete/toggle operations
- **FR-009**: System MUST validate that task titles are non-empty
- **FR-010**: System MUST provide a menu option to exit the application
- **FR-011**: System MUST handle invalid menu selections gracefully
- **FR-012**: System MUST handle non-numeric ID input gracefully
- **FR-013**: System MUST run in a continuous loop until user explicitly exits

### Non-Functional Requirements

- **NFR-001**: Application MUST run on Python 3.13+
- **NFR-002**: Application MUST NOT use any external dependencies (standard library only)
- **NFR-003**: Application MUST NOT persist data beyond the current session
- **NFR-004**: Application MUST NOT use files, databases, or network connections
- **NFR-005**: Application startup time MUST be under 1 second

### Key Entities

- **Task**: Represents a single todo item
  - `id` (int): Unique identifier, auto-incremented, immutable after creation
  - `title` (str): Task description, 1-200 characters, mutable
  - `completed` (bool): Completion status, default False, mutable

### Data Model Constraints

- Task IDs are positive integers starting from 1
- Task IDs are never reused within a session
- Task titles cannot be empty or whitespace-only
- Task completion status defaults to False (incomplete)

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can complete all basic task operations (add, view, update, delete, toggle) within 30 seconds each
- **SC-002**: Application displays appropriate feedback for all user actions within 100ms
- **SC-003**: Users experience zero crashes during normal operation sequences
- **SC-004**: All error messages clearly indicate what went wrong and how to proceed
- **SC-005**: Menu navigation requires no more than 2 inputs to reach any operation

## Out of Scope (Explicitly Excluded)

The following are NOT part of Phase I and MUST NOT be implemented:

- File-based persistence
- Database storage
- Web interface or API
- User authentication
- Multiple user support
- Task categories or tags
- Task due dates or priorities
- Task search or filtering
- Task sorting
- Undo/redo functionality
- Import/export functionality
- Configuration files
- Logging to files
- Any network operations

## CLI Interaction Flow

```
=== Todo Application ===

Main Menu:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit

Select option: _
```

### Menu Flow Details

1. **Add Task Flow**:
   - Prompt: "Enter task title: "
   - Success: "Task added successfully (ID: X)"
   - Error: "Task title cannot be empty"

2. **View Tasks Flow**:
   - Empty: "No tasks found."
   - With tasks: Display formatted list

3. **Update Task Flow**:
   - Prompt: "Enter task ID to update: "
   - Prompt: "Enter new title: "
   - Success: "Task updated successfully"
   - Error: "Task not found: ID X" or "Task title cannot be empty"

4. **Delete Task Flow**:
   - Prompt: "Enter task ID to delete: "
   - Success: "Task deleted successfully"
   - Error: "Task not found: ID X"

5. **Mark Complete/Incomplete Flow**:
   - Prompt: "Enter task ID: "
   - Success: "Task marked as complete/incomplete"
   - Error: "Task not found: ID X"

6. **Exit Flow**:
   - Message: "Goodbye!"
   - Application terminates

## Assumptions

- Single user environment (no concurrent access considerations)
- Terminal supports standard input/output
- UTF-8 encoding for task titles
- User has basic familiarity with command-line interfaces
