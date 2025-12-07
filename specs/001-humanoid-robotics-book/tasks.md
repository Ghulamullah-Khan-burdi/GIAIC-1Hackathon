# Tasks: Humanoid Robotics Book

**Input**: Design documents from `specs/001-humanoid-robotics-book/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Organization**: Tasks are grouped by user story (Module) to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- Book content will reside in `book/` at the repository root.
- Code examples will be in `examples/`.
- Structure: `book/module-<number>-<name>/<chapter>-<title>.md`

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Initialize the Docusaurus project and basic structure.

- [x] T001 Initialize a new Docusaurus project in the repository root.
- [x] T002 Configure `docusaurus.config.js` with the book title "Humanoid Robotics: From Scratch" and theme settings.
- [x] T003 Create the primary content directory `book/`.
- [x] T004 Create the code examples directory `examples/`.
- [x] T005 Update the sidebar in `docusaurus.config.js` to reflect the four-module structure.

---

## Phase 2: User Story 1 - ROS 2 Foundations (Priority: P1) 🎯 MVP

**Goal**: Deliver the first module teaching students the fundamentals of ROS 2.
**Independent Test**: A user can follow the chapters to install ROS 2, create nodes/topics, and run the exercises successfully.

### Implementation for User Story 1

- [x] T006 [US1] Create directory `book/01-ros2-foundations/`.
- [x] T007 [P] [US1] Write Chapter 1 content ("What is ROS 2 & Why It Matters") in `book/01-ros2-foundations/01-intro-to-ros2.md`.
- [x] T008 [P] [US1] Write Chapter 2 content ("Nodes, Topics, Services, Parameters") in `book/01-ros2-foundations/02-ros-graph-concepts.md`.
- [x] T009 [P] [US1] Write Chapter 3 content ("Robot Sensors & Motor Control Pipelines") in `book/01-ros2-foundations/03-sensor-motor-pipelines.md`.
- [x] T010 [P] [US1] Write Chapter 4 content ("ROS 2 Actions & Navigation Basics") in `book/01-ros2-foundations/04-actions-and-navigation.md`.
- [x] T011 [P] [US1] Write Chapter 5 content ("Launch Files & Package Architecture") in `book/01-ros2-foundations/05-launch-files-packages.md`.
- [x] T012 [P] [US1] Create exercise code for Chapter 2 (Publisher/Subscriber) in `examples/ros2/us1-ch2-pubsub/`.
- [x] T013 [P] [US1] Create exercise code for Chapter 3 (Simulated IMU-controlled robot) in `examples/ros2/us1-ch3-imu-robot/`.
- [x] T014 [P] [US1] Create exercise code for Chapter 5 (Simple robot launch file) in `examples/ros2/us1-ch5-launch-file/`.

---

## Phase 3: User Story 2 - Digital Twin Simulation (Priority: P1)

**Goal**: Deliver the second module teaching students to create and simulate robots in virtual worlds.
**Independent Test**: A user can follow the chapters to build a URDF, simulate it in Gazebo, and integrate with Unity.

### Implementation for User Story 2

- [x] T015 [US2] Create directory `book/02-digital-twin-simulation/`.
- [x] T016 [P] [US2] Write Chapter 1 content ("What Is a Digital Twin?") in `book/02-digital-twin-simulation/01-intro-to-digital-twins.md`.
- [x] T017 [P] [US2] Write Chapter 2 content ("Building a Basic Robot URDF/Xacro") in `book/02-digital-twin-simulation/02-building-urdf-xacro.md`.
- [x] T018 [P] [US2] Write Chapter 3 content ("Gazebo Simulation Basics") in `book/02-digital-twin-simulation/03-gazebo-basics.md`.
- [x] T019 [P] [US2] Write Chapter 4 content ("Unity Robotics Integration") in `book/02-digital-twin-simulation/04-unity-robotics-hub.md`.
- [x] T020 [P] [US2] Write Chapter 5 content ("Creating a Full Digital Twin") in `book/02-digital-twin-simulation/05-full-digital-twin.md`.
- [x] T021 [P] [US2] Create URDF asset for Chapter 2 exercise (simple humanoid torso) in `examples/urdf/us2-ch2-torso.urdf.xacro`.
- [x] T022 [P] [US2] Create Gazebo world and launch files for Chapter 3 exercise (balancing humanoid) in `examples/gazebo/us2-ch3-balancing/`.
- [x] T023 [P] [US2] Create Unity project/scene for Chapter 4 exercise (ROS-controlled robot) in `examples/unity/us2-ch4-ros-control/`.

---

## Phase 4: User Story 3 - The AI Robot Brain (Priority: P2)

**Goal**: Deliver the third module teaching students to integrate AI models for perception and control using NVIDIA Isaac.
**Independent Test**: A user can follow the chapters to run perception and motion planning exercises in Isaac Sim.

### Implementation for User Story 3

- [x] T024 [US3] Create directory `book/03-ai-robot-brain-nvidia/`.
- [x] T025 [P] [US3] Write Chapter 1 content ("Introduction to Isaac") in `book/03-ai-robot-brain-nvidia/01-intro-to-isaac.md`.
- [x] T026 [P] [US3] Write Chapter 2 content ("Perception Pipelines") in `book/03-ai-robot-brain-nvidia/02-perception-pipelines.md`.
- [x] T027 [P] [US3] Write Chapter 3 content ("Motion Planning & Control") in `book/03-ai-robot-brain-nvidia/03-motion-planning.md`.
- [x] T028 [P] [US3] Write Chapter 4 content ("RL & Imitation Learning") in `book/03-ai-robot-brain-nvidia/04-reinforcement-learning.md`.
- [x] T029 [P] [US3] Write Chapter 5 content ("Integrating Isaac with ROS") in `book/03-ai-robot-brain-nvidia/05-isaac-ros-bridge.md`.
- [x] T030 [P] [US3] Create Isaac Sim project for Chapter 2 exercise (object detection) in `examples/isaac/us3-ch2-detection/`.
- [x] T031 [P] [US3] Create Isaac Sim project for Chapter 3 exercise (robot arm pick) in `examples/isaac/us3-ch3-pick-object/`.
- [x] T032 [P] [US3] Create Isaac Sim project for Chapter 4 exercise (balancing policy) in `examples/isaac/us3-ch4-balancing-rl/`.

---

## Phase 5: User Story 4 - Vision-Language-Action (VLA) (Priority: P2)

**Goal**: Deliver the fourth module teaching students to build robots that understand and act on natural language commands.
**Independent Test**: A user can follow the chapters to build and run an end-to-end VLA pipeline.

### Implementation for User Story 4

- [x] T033 [US4] Create directory `book/04-vla-interaction/`.
- [x] T034 [P] [US4] Write Chapter 1 content ("What Are VLA Systems?") in `book/04-vla-interaction/01-intro-to-vla.md`.
- [x] T035 [P] [US4] Write Chapter 2 content ("Perception: Seeing the World") in `book/04-vla-interaction/02-vla-perception.md`.
- [x] T036 [P] [US4] Write Chapter 3 content ("Planning: Understanding Instructions") in `book/04-vla-interaction/03-vla-planning.md`.
- [x] T037 [P] [US4] Write Chapter 4 content ("Acting: Executing Behaviors") in `book/04-vla-interaction/04-vla-acting.md`.
- [x] T038 [P] [US4] Write Chapter 5 content ("End-to-End VLA Pipeline") in `book/04-vla-interaction/05-e2e-vla-pipeline.md`.
- [x] T039 [P] [US4] Create project for Chapter 5 exercise (end-to-end "pick up the red cube" pipeline) in `examples/vla/us4-ch5-full-pipeline/`.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final review, cleanup, and deployment.

- [ ] T040 Review all module content for clarity, consistency, and technical accuracy.
- [ ] T041 [P] Test all code examples and exercises to ensure they run correctly.
- [ ] T042 Validate all internal links and navigation in the Docusaurus build.
- [x] T043 Run `npm run build` to ensure the site builds without errors.
- [ ] T044 Deploy the final book to GitHub Pages.

---

## Dependencies & Execution Order

- **Setup (Phase 1)** must be completed before any content creation.
- **User Stories (Modules)** can be worked on in parallel after setup is complete, but should be released in priority order (US1/US2, then US3/US4).
- **Within each User Story**, chapter writing can happen in parallel. Exercise creation depends on the corresponding chapter's content being finalized.
- **Polish (Phase 6)** depends on all desired user stories being complete.

## Implementation Strategy

### MVP First (Modules 1 & 2)

1. Complete Phase 1: Setup.
2. Complete Phase 2: User Story 1 (ROS 2 Foundations).
3. Complete Phase 3: User Story 2 (Digital Twin Simulation).
4. **STOP and VALIDATE**: Test the first two modules thoroughly. These form the core foundational knowledge.
5. Deploy/demo the MVP.

### Incremental Delivery

1. Add Phase 4: User Story 3 (The AI Robot Brain).
2. Add Phase 5: User Story 4 (Vision-Language-Action).
3. Complete Phase 6: Polish and final deployment.