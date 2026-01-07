---
description: "Task list for Todo In-Memory Python Console App implementation"
---

# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/1-todo-app/`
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

- [x] T001 Create project structure per implementation plan (must follow modular architecture: models, manager, CLI)
- [x] T002 Initialize Python 3.13+ project with UV for dependency management (as per constitution)
- [x] T003 [P] Configure linting and formatting tools for Python (PEP 8 compliance)
- [x] T004 [P] Create src directory structure: src/models/, src/manager/, src/cli/
- [x] T005 [P] Create tests directory structure: tests/unit/, tests/integration/
- [x] T006 Create __init__.py files in all directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T007 Create in-memory storage framework (no persistence - as per constitution)
- [x] T008 [P] Implement error handling and logging infrastructure for console app
- [x] T009 [P] Setup CLI argument parsing structure
- [x] T010 Create base models/entities that all stories depend on (in-memory only)
- [x] T011 Configure application state management (in-memory only)
- [x] T012 Setup environment configuration management

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with auto-generated IDs and default "pending" status

**Independent Test**: User can successfully add a new task with a title and see it assigned an auto-generated ID with a default "pending" status.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T013 [P] [US1] Unit test for Task model creation in tests/unit/models/test_todo_model.py
- [x] T014 [P] [US1] Unit test for adding task functionality in tests/unit/manager/test_todo_manager.py
- [x] T015 [P] [US1] Integration test for add command in tests/integration/test_add_task.py

### Implementation for User Story 1

- [x] T016 [P] [US1] Create Task model in src/models/todo_model.py (in-memory only, as per constitution)
- [x] T017 [US1] Implement TodoManager add_task method in src/manager/todo_manager.py (follows modular architecture)
- [x] T018 [US1] Implement add command in src/cli/todo_cli.py (follows modular architecture)
- [x] T019 [US1] Add validation and error handling for task titles
- [x] T020 [US1] Add logging for user story 1 operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all their tasks with their ID, title, and status

**Independent Test**: User can see a list of all tasks with their IDs, titles, and current status (pending/done).

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T021 [P] [US2] Unit test for viewing all tasks in tests/unit/manager/test_view_tasks.py
- [x] T022 [P] [US2] Integration test for list command in tests/integration/test_list_tasks.py

### Implementation for User Story 2

- [x] T023 [P] [US2] Create method to get all tasks in src/manager/todo_manager.py (in-memory only, as per constitution)
- [x] T024 [US2] Implement list command in src/cli/todo_cli.py (follows modular architecture)
- [x] T025 [US2] Add formatting for task display
- [x] T026 [US2] Add validation and error handling for empty task lists

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Complete Tasks (Priority: P2)

**Goal**: Enable users to mark specific tasks as complete by ID

**Independent Test**: User can mark a specific task as done using its ID and see the status change.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T027 [P] [US3] Unit test for completing tasks in tests/unit/manager/test_complete_task.py
- [x] T028 [P] [US3] Integration test for complete command in tests/integration/test_complete_task.py

### Implementation for User Story 3

- [x] T029 [P] [US3] Create method to update task status in src/manager/todo_manager.py (in-memory only, as per constitution)
- [x] T030 [US3] Implement complete command in src/cli/todo_cli.py (follows modular architecture)
- [x] T031 [US3] Add validation and error handling for invalid task IDs
- [x] T032 [US3] Add logging for user story 3 operations

**Checkpoint**: User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Title (Priority: P3)

**Goal**: Enable users to edit the title of a specific task using its ID

**Independent Test**: User can update the title of a specific task using its ID.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T033 [P] [US4] Unit test for updating task titles in tests/unit/manager/test_update_task.py
- [x] T034 [P] [US4] Integration test for update command in tests/integration/test_update_task.py

### Implementation for User Story 4

- [x] T035 [P] [US4] Create method to update task title in src/manager/todo_manager.py (in-memory only, as per constitution)
- [x] T036 [US4] Implement update command in src/cli/todo_cli.py (follows modular architecture)
- [x] T037 [US4] Add validation and error handling for invalid task IDs and empty titles
- [x] T038 [US4] Add logging for user story 4 operations

**Checkpoint**: User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Enable users to remove specific tasks using their ID

**Independent Test**: User can delete a specific task using its ID and see it removed from the list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T039 [P] [US5] Unit test for deleting tasks in tests/unit/manager/test_delete_task.py
- [x] T040 [P] [US5] Integration test for delete command in tests/integration/test_delete_task.py

### Implementation for User Story 5

- [x] T041 [P] [US5] Create method to delete tasks in src/manager/todo_manager.py (in-memory only, as per constitution)
- [x] T042 [US5] Implement delete command in src/cli/todo_cli.py (follows modular architecture)
- [x] T043 [US5] Add validation and error handling for invalid task IDs
- [x] T044 [US5] Add logging for user story 5 operations

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T045 [P] Documentation updates in README.md
- [x] T046 Code cleanup and refactoring
- [x] T047 Performance optimization across all stories
- [x] T048 [P] Additional unit tests (if requested) in tests/unit/
- [x] T049 Security hardening
- [x] T050 Run quickstart.md validation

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

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model creation in tests/unit/models/test_todo_model.py"
Task: "Unit test for adding task functionality in tests/unit/manager/test_todo_manager.py"
Task: "Integration test for add command in tests/integration/test_add_task.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in src/models/todo_model.py"
```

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

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence