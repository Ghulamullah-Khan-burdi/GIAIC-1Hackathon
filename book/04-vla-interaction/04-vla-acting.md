---
sidebar_position: 4
---

# Chapter 4: Acting: Executing Behaviors

The final, and arguably most important, pillar of a Vision-Language-Action (VLA) system is **Action**. This is where the robot translates its understanding of the world and its carefully planned sequence of sub-tasks into physical movements that change the state of the real world.

Executing behaviors for a humanoid robot is complex, requiring precise control over many degrees of freedom, coordination of multiple limbs, and continuous adaptation to unforeseen circumstances.

## Connecting LLM Plans to ROS Actions

As we saw in Chapter 3, an LLM can decompose a high-level human instruction into a sequence of abstract sub-tasks (e.g., `grasp(object)`, `navigate_to(location)`). The challenge now is to bridge the gap between these abstract sub-tasks and the low-level motor commands our robot understands.

This is typically done through a **skill manager** or **task planner** that interfaces with the robot's ROS 2 action servers and service clients.

The process might look like this:

1.  **LLM Output**: The VLA system's language model outputs a structured plan, perhaps a JSON object representing a sequence of skills to execute:
    ```json
    [
        {"skill": "navigate_to", "params": {"target": "kitchen_counter"}},
        {"skill": "grasp_object", "params": {"object_name": "red_mug", "location": {"x": 0.5, "y": 0.2, "z": 0.8}}},
        {"skill": "navigate_to", "params": {"target": "human_location"}},
        {"skill": "place_object", "params": {"object_name": "red_mug", "location": {"x": 0.0, "y": 0.0, "z": 1.0}}}
    ]
    ```
2.  **Skill Dispatcher Node**: A dedicated ROS 2 node subscribes to this LLM-generated plan. For each `skill` in the plan, it does the following:
    -   **Identify ROS Action/Service**: It looks up which specific ROS 2 Action or Service corresponds to the abstract skill. For `navigate_to`, it might call the Nav2 Action server (`/navigate_to_pose`). For `grasp_object`, it might call a custom `grasp_controller` Action server.
    -   **Map Parameters**: It maps the parameters from the LLM's output (e.g., `target: "kitchen_counter"`) to the specific goal message format required by the ROS 2 Action/Service.
    -   **Send Goal/Request**: It sends the goal to the appropriate ROS 2 Action server or calls the ROS 2 Service.
3.  **Execute & Monitor**: The robot's underlying controllers (e.g., Nav2, MoveIt 2) then execute the low-level commands to perform the physical action. The skill dispatcher continuously monitors the feedback and result from the ROS Action/Service.

## Safety and Correction Loops

Executing actions in the real world is fraught with uncertainty. Things go wrong. The robot might bump into an unexpected obstacle, or fail to grasp an object. A robust VLA system needs built-in safety and correction loops.

### 1. Pre-execution Checks

Before executing any major action, the system should perform checks:
-   **Collision Check**: Is the planned path clear? Use the robot's perception system to verify the environment hasn't changed since the plan was made.
-   **Feasibility Check**: Can the robot physically perform the action given its current state and environment?
-   **Safety Zones**: Ensure the robot will not enter any forbidden zones.

### 2. Runtime Monitoring and Feedback

During execution, the robot continuously monitors its state and the environment:
-   **Sensor Feedback**: Is the arm moving as expected? Is the gripper closing around the object? Is there an unexpected force being applied?
-   **Progress Tracking**: Is the robot making progress towards its goal? If it's navigating, is it getting closer to the target?
-   **Anomaly Detection**: Using AI models to detect unusual sensor readings or robot behavior that might indicate a problem.

### 3. Error Recovery and Re-planning

If an error is detected, the VLA system needs a strategy to recover:
-   **Halt Motion**: Immediately stop all motion to prevent damage or injury.
-   **Identify Cause**: Use perception and internal diagnostics to determine why the error occurred (e.g., "gripper failed to close because object slipped," "path blocked by unknown obstacle").
-   **Re-plan/Re-prompt**:
    -   If the error is minor and has a known recovery strategy (e.g., "re-attempt grasp"), the system can try again.
    -   If the error is significant or unexpected, the LLM might be invoked again for re-planning. It might ask the human for clarification: "I tried to pick up the mug, but it slipped. Should I try again, or should I get a different mug?"
    -   The system might even try to generate a new sub-plan to resolve the issue (e.g., "move obstacle").

These safety and correction loops are vital for real-world deployment, allowing robots to operate robustly and safely in complex environments.

---
## Exercise: Robot Picks an Object Using a VLA Plan

This exercise outlines the final step of a VLA pipeline where a robot executes a high-level plan to pick an object.

1.  **Scene Setup (Isaac Sim)**:
    -   Launch Isaac Sim.
    -   Load a scene with a humanoid robot (or a robot arm like Franka Emika) and several objects on a table.
    -   Ensure the ROS 2 Bridge is configured to:
        -   Publish the camera feed to `/robot/camera/rgb`.
        -   Receive joint commands for the robot arm via a ROS 2 topic (e.g., `/robot/joint_command`).
2.  **Implement a Simple Perception Node**:
    -   Build upon the `object_descriptor_node` from Chapter 2. Instead of just describing, have it publish the 3D pose of a detected object (e.g., a specific "red cube") to a ROS 2 topic like `/perception/object_pose` (`geometry_msgs/msg/PoseStamped`).
3.  **Implement a Simple Planning Node (`vla_planner_node`)**:
    -   This node simulates the LLM's role in task decomposition. It subscribes to a `/user_command` topic (type `std_msgs/String`).
    -   When it receives a command like `"Pick up the red cube"`, it parses it (using simple string matching) and publishes a sequence of simplified action commands to an `/action_dispatcher/execute_skill` topic (e.g., a custom message type or a `std_msgs/String` with JSON payload).
    -   Example output: `{ "skill": "go_to_object", "object": "red_cube" }`, then `{ "skill": "grasp", "object": "red_cube" }`, then `{ "skill": "lift", "object": "red_cube" }`.
4.  **Implement an Action Dispatcher Node (`action_dispatcher_node`)**:
    -   This node subscribes to `/action_dispatcher/execute_skill`.
    -   When it receives a skill command:
        -   **`go_to_object`**: Subscribes to `/perception/object_pose` to get the target object's 3D location. It then converts this into joint commands (e.g., hardcoded joint angles or a simple inverse kinematics solution) and publishes them to `/robot/joint_command`.
        -   **`grasp`**: Publishes a command to close the gripper (if applicable).
        -   **`lift`**: Publishes joint commands to lift the arm.
5.  **Run the System**:
    -   Launch Isaac Sim.
    -   Start your perception node.
    -   Start your `vla_planner_node`.
    -   Start your `action_dispatcher_node`.
    -   In a new terminal, publish a user command: `ros2 topic pub /user_command std_msgs/msg/String "{data: 'Pick up the red cube'}"`
6.  **Verify**:
    -   Observe the robot in Isaac Sim. It should move its arm, approach the red cube, perform a grasping motion, and then lift the cube.

This exercise provides a conceptual framework for how an LLM-generated plan can be executed by a robot, demonstrating the critical link from abstract instruction to physical action.
