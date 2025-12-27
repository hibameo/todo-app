# Tasks: Phase I – In-Memory Console Todo

**Input**: Design documents from `/specs/001-phase1-inmemory-console/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md

**Tests**: Unit and integration tests included per Testing Discipline (Constitution VI).

**Organization**: Tasks grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1-US6, CORE for shared)
- Exact file paths included in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 [P] [CORE] Create project directory structure: `src/`, `src/models/`, `src/services/`, `src/cli/`, `tests/`, `tests/unit/`, `tests/integration/`
- [ ] T002 [P] [CORE] Create `src/__init__.py` package marker
- [ ] T003 [P] [CORE] Create `src/models/__init__.py` package marker
- [ ] T004 [P] [CORE] Create `src/services/__init__.py` package marker
- [ ] T005 [P] [CORE] Create `src/cli/__init__.py` package marker
- [ ] T006 [P] [CORE] Create `tests/__init__.py` package marker
- [ ] T007 [P] [CORE] Create `tests/unit/__init__.py` package marker
- [ ] T008 [P] [CORE] Create `tests/integration/__init__.py` package marker
- [ ] T009 [CORE] Create `pyproject.toml` with pytest configuration (no external dependencies beyond pytest for testing)

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T010 [CORE] Create custom exceptions in `src/exceptions.py`: `TodoError`, `TaskNotFoundError`, `ValidationError`
- [ ] T011 [CORE] Create Task dataclass in `src/models/task.py` with id, title, completed fields
- [ ] T012 [CORE] Create TaskService class skeleton in `src/services/task_service.py` with storage dict and next_id counter
- [ ] T013 [CORE] Add title validation helper in `src/services/task_service.py`: `_validate_title(title: str) -> str`

### Tests for Foundational

- [ ] T014 [P] [CORE] Unit test for Task dataclass in `tests/unit/test_task.py`: creation, default values, equality
- [ ] T015 [P] [CORE] Unit test for custom exceptions in `tests/unit/test_exceptions.py`: instantiation and messages

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: User can add new tasks to the todo list
**Spec Reference**: spec.md > User Story 1

**Independent Test**: Create a TaskService, call add_task(), verify task returned with correct ID and title

### Implementation for User Story 1

- [ ] T016 [US1] Implement `TaskService.add_task(title: str) -> Task` in `src/services/task_service.py`
  - Validate title (non-empty, max 200 chars)
  - Assign next ID and increment counter
  - Create Task and store in dict
  - Return created Task

### Tests for User Story 1

- [ ] T017 [US1] Unit test in `tests/unit/test_task_service.py`: `test_add_task_success`
- [ ] T018 [US1] Unit test in `tests/unit/test_task_service.py`: `test_add_task_empty_title_raises`
- [ ] T019 [US1] Unit test in `tests/unit/test_task_service.py`: `test_add_task_whitespace_title_raises`
- [ ] T020 [US1] Unit test in `tests/unit/test_task_service.py`: `test_add_task_long_title_truncates`
- [ ] T021 [US1] Unit test in `tests/unit/test_task_service.py`: `test_add_task_increments_id`

**Checkpoint**: User Story 1 complete - can add tasks

---

## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: User can view all tasks in the list
**Spec Reference**: spec.md > User Story 2

**Independent Test**: Add multiple tasks, call get_all_tasks(), verify all tasks returned

### Implementation for User Story 2

- [ ] T022 [US2] Implement `TaskService.get_all_tasks() -> list[Task]` in `src/services/task_service.py`
  - Return list of all tasks (copy, not reference)
  - Return empty list if no tasks

- [ ] T023 [US2] Implement `TaskService.get_task(task_id: int) -> Task | None` in `src/services/task_service.py`
  - Return task if found, None if not

### Tests for User Story 2

- [ ] T024 [P] [US2] Unit test in `tests/unit/test_task_service.py`: `test_get_all_tasks_empty`
- [ ] T025 [P] [US2] Unit test in `tests/unit/test_task_service.py`: `test_get_all_tasks_multiple`
- [ ] T026 [P] [US2] Unit test in `tests/unit/test_task_service.py`: `test_get_task_exists`
- [ ] T027 [P] [US2] Unit test in `tests/unit/test_task_service.py`: `test_get_task_not_exists`

**Checkpoint**: User Stories 1 & 2 complete - can add and view tasks

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P2)

**Goal**: User can toggle task completion status
**Spec Reference**: spec.md > User Story 3

**Independent Test**: Add task, mark complete, verify status changed

### Implementation for User Story 3

- [ ] T028 [US3] Implement `TaskService.mark_complete(task_id: int) -> Task` in `src/services/task_service.py`
  - Find task by ID or raise TaskNotFoundError
  - Set completed = True
  - Return updated task

- [ ] T029 [US3] Implement `TaskService.mark_incomplete(task_id: int) -> Task` in `src/services/task_service.py`
  - Find task by ID or raise TaskNotFoundError
  - Set completed = False
  - Return updated task

### Tests for User Story 3

- [ ] T030 [P] [US3] Unit test in `tests/unit/test_task_service.py`: `test_mark_complete_success`
- [ ] T031 [P] [US3] Unit test in `tests/unit/test_task_service.py`: `test_mark_complete_not_found`
- [ ] T032 [P] [US3] Unit test in `tests/unit/test_task_service.py`: `test_mark_incomplete_success`
- [ ] T033 [P] [US3] Unit test in `tests/unit/test_task_service.py`: `test_mark_incomplete_not_found`

**Checkpoint**: User Story 3 complete - can toggle completion status

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: User can update a task's title
**Spec Reference**: spec.md > User Story 4

**Independent Test**: Add task, update title, verify new title persists

### Implementation for User Story 4

- [ ] T034 [US4] Implement `TaskService.update_task(task_id: int, title: str) -> Task` in `src/services/task_service.py`
  - Find task by ID or raise TaskNotFoundError
  - Validate new title
  - Update title
  - Return updated task

### Tests for User Story 4

- [ ] T035 [P] [US4] Unit test in `tests/unit/test_task_service.py`: `test_update_task_success`
- [ ] T036 [P] [US4] Unit test in `tests/unit/test_task_service.py`: `test_update_task_not_found`
- [ ] T037 [P] [US4] Unit test in `tests/unit/test_task_service.py`: `test_update_task_empty_title_raises`

**Checkpoint**: User Story 4 complete - can update task titles

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: User can delete a task
**Spec Reference**: spec.md > User Story 5

**Independent Test**: Add task, delete it, verify it no longer appears in list

### Implementation for User Story 5

- [ ] T038 [US5] Implement `TaskService.delete_task(task_id: int) -> bool` in `src/services/task_service.py`
  - Find task by ID or raise TaskNotFoundError
  - Remove from storage
  - Return True

### Tests for User Story 5

- [ ] T039 [P] [US5] Unit test in `tests/unit/test_task_service.py`: `test_delete_task_success`
- [ ] T040 [P] [US5] Unit test in `tests/unit/test_task_service.py`: `test_delete_task_not_found`
- [ ] T041 [P] [US5] Unit test in `tests/unit/test_task_service.py`: `test_delete_task_id_not_reused`

**Checkpoint**: User Story 5 complete - can delete tasks

---

## Phase 8: User Story 6 - CLI Interface (Priority: P1)

**Goal**: Menu-driven interface for all operations
**Spec Reference**: spec.md > User Story 6, CLI Interaction Flow

**Independent Test**: Run application, execute each menu option, verify correct behavior

### Implementation for User Story 6

- [ ] T042 [US6] Create MenuOption enum in `src/cli/menu.py` with options 1-7
- [ ] T043 [US6] Create Menu class in `src/cli/menu.py` with TaskService dependency
- [ ] T044 [US6] Implement `Menu.display()` to print menu options
- [ ] T045 [US6] Implement `Menu.get_choice() -> MenuOption` with input validation
- [ ] T046 [US6] Implement `Menu._get_task_id() -> int` helper for ID input with validation
- [ ] T047 [US6] Implement `Menu._get_title() -> str` helper for title input
- [ ] T048 [US6] Implement `Menu._display_tasks()` to format and print task list
- [ ] T049 [US6] Implement `Menu._handle_add_task()` to add task via service
- [ ] T050 [US6] Implement `Menu._handle_view_tasks()` to display all tasks
- [ ] T051 [US6] Implement `Menu._handle_update_task()` to update task via service
- [ ] T052 [US6] Implement `Menu._handle_delete_task()` to delete task via service
- [ ] T053 [US6] Implement `Menu._handle_mark_complete()` to mark task complete
- [ ] T054 [US6] Implement `Menu._handle_mark_incomplete()` to mark task incomplete
- [ ] T055 [US6] Implement `Menu.execute(choice: MenuOption)` dispatch method
- [ ] T056 [US6] Create main entry point in `src/main.py` with run loop and KeyboardInterrupt handling

### Tests for User Story 6

- [ ] T057 [US6] Integration test in `tests/integration/test_cli.py`: `test_add_task_flow`
- [ ] T058 [US6] Integration test in `tests/integration/test_cli.py`: `test_view_tasks_empty`
- [ ] T059 [US6] Integration test in `tests/integration/test_cli.py`: `test_view_tasks_with_items`
- [ ] T060 [US6] Integration test in `tests/integration/test_cli.py`: `test_invalid_menu_option`
- [ ] T061 [US6] Integration test in `tests/integration/test_cli.py`: `test_invalid_task_id_format`
- [ ] T062 [US6] Integration test in `tests/integration/test_cli.py`: `test_task_not_found_error`
- [ ] T063 [US6] Integration test in `tests/integration/test_cli.py`: `test_full_crud_cycle`

**Checkpoint**: Full application complete and testable

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Final quality assurance and documentation

- [ ] T064 [P] [CORE] Add module docstrings to all Python files
- [ ] T065 [P] [CORE] Verify all type hints are complete and correct
- [ ] T066 [CORE] Run full test suite: `pytest --cov=src`
- [ ] T067 [CORE] Verify quickstart.md instructions work end-to-end
- [ ] T068 [CORE] Create README.md with project overview and run instructions

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup)
    ↓
Phase 2 (Foundational) ← BLOCKS all user stories
    ↓
┌───┴───┬───────┬───────┬───────┐
↓       ↓       ↓       ↓       ↓
Phase 3 Phase 4 Phase 5 Phase 6 Phase 7
(US1)   (US2)   (US3)   (US4)   (US5)
    ↓       ↓       ↓       ↓       ↓
    └───────┴───────┴───────┴───────┘
                    ↓
              Phase 8 (CLI) ← Integrates all services
                    ↓
              Phase 9 (Polish)
```

### Critical Path

1. T001-T009 (Setup) - Parallel
2. T010-T015 (Foundational) - Sequential
3. T016-T021 (US1: Add) - Sequential
4. T022-T027 (US2: View) - Can parallel with US3-US5
5. T042-T063 (US6: CLI) - Requires US1-US5 complete
6. T064-T068 (Polish) - Final

### Parallel Opportunities

Within each phase, tasks marked [P] can run in parallel:
- All `__init__.py` files (T002-T008)
- All exception tests (T014-T015)
- All user story tests within a phase

---

## Implementation Strategy

### MVP First (Recommended)

1. Complete Phases 1-2 (Setup + Foundation)
2. Complete Phase 3 (US1: Add Task) - Minimal viable functionality
3. Complete Phase 4 (US2: View Tasks) - Can see what was added
4. Complete Phase 8 (US6: CLI) - Basic interface working
5. **VALIDATE**: Test add and view through CLI
6. Complete Phases 5-7 (US3-US5) - Additional operations
7. Complete Phase 9 (Polish)

### Task Count Summary

| Phase | Tasks | Purpose |
|-------|-------|---------|
| 1 | 9 | Setup |
| 2 | 6 | Foundation |
| 3 | 6 | Add Task |
| 4 | 6 | View Tasks |
| 5 | 6 | Mark Complete |
| 6 | 4 | Update Task |
| 7 | 4 | Delete Task |
| 8 | 22 | CLI Interface |
| 9 | 5 | Polish |
| **Total** | **68** | |

---

## Notes

- All tasks traceable to spec.md requirements
- Tests validate acceptance scenarios from spec
- No features beyond Phase I scope
- Constitution principles embedded in implementation approach
