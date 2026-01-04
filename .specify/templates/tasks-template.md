---

description: "Task list template for feature implementation"
---

# Tasks: [FEATURE NAME]

**Input**: Design documents from `/specs/[###-feature-name]/`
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

<!-- 
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.
  
  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/
  
  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment
  
  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan for CLI Todo application
- [ ] T002 Initialize Python 3.13+ project with UV package manager
- [ ] T003 [P] Configure linting and formatting tools (e.g., ruff, black)
- [ ] T004 Create requirements.txt or pyproject.toml with dependencies
- [ ] T005 Set up basic testing framework (pytest or unittest)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T006 Create base Task model in src/models/task.py
- [ ] T007 [P] Implement in-memory task storage in src/services/task_service.py
- [ ] T008 [P] Setup CLI argument parsing framework in src/cli/main.py
- [ ] T009 Create base models/entities that all stories depend on
- [ ] T010 Configure error handling and logging infrastructure
- [ ] T011 Setup environment configuration management

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks via CLI command

**Independent Test**: User can run `python todo.py add "Buy groceries"` and see the task added to the list

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T012 [P] [US1] Unit test for Task model creation in tests/unit/test_models/test_task.py
- [ ] T013 [P] [US1] Unit test for add_task functionality in tests/unit/test_services/test_task_service.py
- [ ] T014 [P] [US1] Integration test for add command in tests/integration/test_cli.py

### Implementation for User Story 1

- [ ] T015 [P] [US1] Create Task model in src/models/task.py (depends on T006)
- [ ] T016 [US1] Implement add_task functionality in src/services/task_service.py (depends on T007)
- [ ] T017 [US1] Implement add command in src/cli/main.py (depends on T008)
- [ ] T018 [US1] Add validation and error handling for add command
- [ ] T019 [US1] Add logging for task creation operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P2)

**Goal**: Allow users to view all tasks via CLI command

**Independent Test**: User can run `python todo.py list` and see all tasks displayed

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T020 [P] [US2] Unit test for get_all_tasks functionality in tests/unit/test_services/test_task_service.py
- [ ] T021 [P] [US2] Integration test for list command in tests/integration/test_cli.py

### Implementation for User Story 2

- [ ] T022 [P] [US2] Implement get_all_tasks functionality in src/services/task_service.py
- [ ] T023 [US2] Implement list command in src/cli/main.py
- [ ] T024 [US2] Add formatting for task display
- [ ] T025 [US2] Integrate with User Story 1 components (reuse Task model)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update and Delete Tasks (Priority: P3)

**Goal**: Allow users to update and delete tasks via CLI commands

**Independent Test**: User can run `python todo.py update 1 "Updated task description"` and `python todo.py delete 1` successfully

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T029 [P] [US3] Unit test for update_task functionality in tests/unit/test_services/test_task_service.py
- [ ] T030 [P] [US3] Unit test for delete_task functionality in tests/unit/test_services/test_task_service.py
- [ ] T031 [P] [US3] Integration test for update and delete commands in tests/integration/test_cli.py

### Implementation for User Story 3

- [ ] T032 [P] [US3] Implement update_task functionality in src/services/task_service.py
- [ ] T033 [P] [US3] Implement delete_task functionality in src/services/task_service.py
- [ ] T034 [US3] Implement update command in src/cli/main.py
- [ ] T035 [US3] Implement delete command in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Mark Task Complete/Incomplete (Priority: P4)

**Goal**: Allow users to mark tasks as complete or incomplete via CLI commands

**Independent Test**: User can run `python todo.py complete 1` and `python todo.py incomplete 1` successfully

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T036 [P] [US4] Unit test for mark_task_complete functionality in tests/unit/test_services/test_task_service.py
- [ ] T037 [P] [US4] Unit test for mark_task_incomplete functionality in tests/unit/test_services/test_task_service.py
- [ ] T038 [P] [US4] Integration test for complete and incomplete commands in tests/integration/test_cli.py

### Implementation for User Story 4

- [ ] T039 [P] [US4] Implement mark_task_complete functionality in src/services/task_service.py
- [ ] T040 [P] [US4] Implement mark_task_incomplete functionality in src/services/task_service.py
- [ ] T041 [US4] Implement complete command in src/cli/main.py
- [ ] T042 [US4] Implement incomplete command in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T043 [P] Documentation updates in docs/ (CLI usage instructions)
- [ ] T044 Code cleanup and refactoring
- [ ] T045 Performance optimization across all stories
- [ ] T046 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T047 Error handling for edge cases (invalid task IDs, etc.)
- [ ] T048 Run quickstart.md validation
- [ ] T049 CLI help text and usage documentation
- [ ] T050 Input validation for all commands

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
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before CLI commands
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
Task: "Unit test for Task model creation in tests/unit/test_models/test_task.py"
Task: "Unit test for add_task functionality in tests/unit/test_services/test_task_service.py"
Task: "Integration test for add command in tests/integration/test_cli.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in src/models/task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Task)
   - Developer B: User Story 2 (View Task List)
   - Developer C: User Story 3 (Update/Delete Tasks)
   - Developer D: User Story 4 (Mark Complete/Incomplete)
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
- CLI commands must follow standard conventions and provide clear feedback
- In-memory storage must be thread-safe if multi-threading is implemented
- Error handling should be consistent across all commands
