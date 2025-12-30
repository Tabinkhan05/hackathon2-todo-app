# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/001-todo-in-memory/`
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

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan: src/todo/__init__.py, src/todo/main.py, src/todo/manager.py
- [ ] T002 Initialize Python project with pyproject.toml configuration
- [ ] T003 [P] Configure linting and formatting tools (e.g., ruff, black)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create base TodoManager class in src/todo/manager.py with empty tasks list and id_counter
- [ ] T005 [P] Implement Task data structure as dictionary with id, title, desc, complete fields in src/todo/manager.py
- [ ] T006 [P] Setup main application loop in src/todo/main.py with basic input handling
- [ ] T007 Create command parsing functionality in src/todo/main.py to handle different commands
- [ ] T008 Configure error handling infrastructure in src/todo/manager.py and src/todo/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with a title and description so they can record new items

**Independent Test**: Can be fully tested by adding a task with a title and description, then verifying it appears in the task list with a unique ID and incomplete status.

### Implementation for User Story 1

- [ ] T009 [US1] Implement add_task method in src/todo/manager.py with proper ID assignment and completion status
- [ ] T010 [US1] Implement command routing for 'add' command in src/todo/main.py
- [ ] T011 [US1] Add validation for title in src/todo/manager.py (non-empty string)
- [ ] T012 [US1] Add success response message for add command in src/todo/main.py
- [ ] T013 [US1] Add error handling for empty title in src/todo/manager.py and src/todo/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view a list of all tasks with their IDs, titles, descriptions, and completion status indicators

**Independent Test**: Can be fully tested by adding tasks, then using the list command to view them all with proper formatting and status indicators.

### Implementation for User Story 2

- [ ] T014 [US2] Implement get_tasks method in src/todo/manager.py to return all tasks
- [ ] T015 [US2] Implement list_tasks display function in src/todo/main.py with proper formatting
- [ ] T016 [US2] Implement command routing for 'list' command in src/todo/main.py
- [ ] T017 [US2] Add proper status indicators ([ ]/[x]) in the display function in src/todo/main.py
- [ ] T018 [US2] Handle empty task list case in src/todo/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Enable users to update a task's title and description by providing its ID

**Independent Test**: Can be fully tested by updating a task's title and description by providing its ID, then verifying the changes are reflected when viewing the task list.

### Implementation for User Story 3

- [ ] T019 [US3] Implement update_task method in src/todo/manager.py with ID validation
- [ ] T020 [US3] Implement command routing for 'update' command in src/todo/main.py
- [ ] T021 [US3] Add ID existence validation in src/todo/manager.py
- [ ] T022 [US3] Add success/error response messages for update command in src/todo/main.py
- [ ] T023 [US3] Add validation for new title in src/todo/manager.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to delete a task by providing its ID

**Independent Test**: Can be fully tested by deleting a task by providing its ID, then verifying it no longer appears in the task list.

### Implementation for User Story 4

- [ ] T024 [US4] Implement delete_task method in src/todo/manager.py with ID validation
- [ ] T025 [US4] Implement command routing for 'delete' command in src/todo/main.py
- [ ] T026 [US4] Add ID existence validation in src/todo/manager.py
- [ ] T027 [US4] Add success/error response messages for delete command in src/todo/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Task Status (Priority: P2)

**Goal**: Enable users to mark a task as complete or incomplete by providing its ID

**Independent Test**: Can be fully tested by marking a task as complete/incomplete by providing its ID, then verifying the status change when viewing the task list.

### Implementation for User Story 5

- [ ] T028 [US5] Implement mark_complete method in src/todo/manager.py with ID validation
- [ ] T029 [US5] Implement mark_incomplete method in src/todo/manager.py with ID validation
- [ ] T030 [US5] Implement command routing for 'mark' command in src/todo/main.py
- [ ] T031 [US5] Implement command routing for 'unmark' command in src/todo/main.py
- [ ] T032 [US5] Add success/error response messages for mark/unmark commands in src/todo/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T033 [P] Add docstrings and type hints to all functions in src/todo/manager.py and src/todo/main.py
- [ ] T034 [P] Add comprehensive error handling for all commands in src/todo/main.py
- [ ] T035 [P] Implement graceful exit functionality for 'quit' command in src/todo/main.py
- [ ] T036 [P] Add input validation for all commands in src/todo/main.py
- [ ] T037 [P] Refactor command parsing to handle arguments with spaces properly in src/todo/main.py
- [ ] T038 [P] Add logging for all operations in src/todo/manager.py
- [ ] T039 Run quickstart.md validation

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services
- Services before endpoints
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
# Launch all implementation tasks for User Story 1 together:
Task: "Implement add_task method in src/todo/manager.py with proper ID assignment and completion status"
Task: "Implement command routing for 'add' command in src/todo/main.py"
Task: "Add validation for title in src/todo/manager.py (non-empty string)"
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