---
description: "Task list for Console Todo App implementation"
---

# Tasks: Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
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

- [x] T001 Create project structure per implementation plan in src/, tests/, utils/
- [x] T002 Initialize Python 3.13+ project with basic requirements
- [x] T003 [P] Configure pytest for unit and integration tests

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create Todo model class in src/models/todo.py with id, title, completed attributes
- [x] T005 [P] Create in-memory repository in src/repositories/todo_repository.py with todos list and next_id counter
- [x] T006 [P] Create validator utility in utils/validators.py for input validation
- [x] T007 Create TodoService in src/services/todo_service.py with business logic methods
- [x] T008 Create CLI interface in src/cli/cli_interface.py with command parsing and rendering functions

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Basic Todo Management (Priority: P1) 🎯 MVP

**Goal**: Enable users to add, view, update, delete, and mark complete todo items through a console interface

**Independent Test**: The user should be able to perform all basic CRUD operations (add, view, update, delete) and mark items as complete through the command-line interface.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T009 [P] [US1] Unit test for add_todo functionality in tests/unit/services/test_todo_service.py
- [x] T010 [P] [US1] Unit test for get_all_todos functionality in tests/unit/services/test_todo_service.py

### Implementation for User Story 1

- [x] T011 [P] [US1] Implement add_todo method in src/services/todo_service.py
- [x] T012 [P] [US1] Implement get_all_todos method in src/services/todo_service.py
- [x] T013 [P] [US1] Implement get_todo_by_id method in src/services/todo_service.py
- [x] T014 [US1] Implement update_todo method in src/services/todo_service.py (depends on T011, T013)
- [x] T015 [US1] Implement delete_todo method in src/services/todo_service.py (depends on T013)
- [x] T016 [US1] Implement mark_complete/mark_incomplete methods in src/services/todo_service.py (depends on T013)
- [x] T017 [US1] Add input validation to service methods using validators from utils/validators.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - In-Memory Storage (Priority: P1)

**Goal**: Store todo items in memory during the session without external persistence mechanisms

**Independent Test**: The application should maintain state during the session but not persist data between sessions.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T018 [P] [US2] Unit test for in-memory storage behavior in tests/unit/repositories/test_todo_repository.py
- [x] T019 [P] [US2] Integration test for session state maintenance in tests/integration/test_session_state.py

### Implementation for User Story 2

- [x] T020 [P] [US2] Implement add method in src/repositories/todo_repository.py
- [x] T021 [P] [US2] Implement get_all method in src/repositories/todo_repository.py
- [x] T022 [P] [US2] Implement get_by_id method in src/repositories/todo_repository.py
- [x] T023 [US2] Implement update method in src/repositories/todo_repository.py (depends on T022)
- [x] T024 [US2] Implement delete method in src/repositories/todo_repository.py (depends on T022)
- [x] T025 [US2] Implement clear method in src/repositories/todo_repository.py
- [x] T026 [US2] Ensure repository maintains state only during session (no persistence)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Deterministic CLI Behavior (Priority: P2)

**Goal**: Provide clear and predictable command responses with proper input validation

**Independent Test**: The application should handle invalid inputs gracefully and provide clear feedback.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T027 [P] [US3] Unit test for command parsing in tests/unit/cli/test_cli_interface.py
- [x] T028 [P] [US3] Unit test for error message handling in tests/unit/cli/test_cli_interface.py

### Implementation for User Story 3

- [x] T029 [P] [US3] Implement parse_command function in src/cli/cli_interface.py
- [x] T030 [P] [US3] Implement display_help function in src/cli/cli_interface.py
- [x] T031 [US3] Implement render_todo_list function in src/cli/cli_interface.py
- [x] T032 [US3] Add error handling for invalid commands in CLI interface
- [x] T033 [US3] Add error handling for invalid parameters in CLI interface
- [x] T034 [US3] Implement main CLI loop in src/main.py connecting all components

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T035 [P] Documentation updates in docs/
- [x] T036 Code cleanup and refactoring
- [x] T037 Performance optimization across all stories
- [x] T038 [P] Additional unit tests (if requested) in tests/unit/
- [x] T039 Security hardening
- [x] T040 Run quickstart.md validation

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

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

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for add_todo functionality in tests/unit/services/test_todo_service.py"
Task: "Unit test for get_all_todos functionality in tests/unit/services/test_todo_service.py"

# Launch all implementation for User Story 1 together:
Task: "Implement add_todo method in src/services/todo_service.py"
Task: "Implement get_all_todos method in src/services/todo_service.py"
Task: "Implement get_todo_by_id method in src/services/todo_service.py"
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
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