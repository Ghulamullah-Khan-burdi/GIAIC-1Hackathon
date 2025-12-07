---
sidebar_position: 3
---

# Chapter 3: Motion Planning & Control

Once a robot perceives an object it wants to interact with (like a cup it needs to pick up), it faces a new, complex problem: how should it move its arm to get to the cup? This isn't as simple as just moving the hand in a straight line. The robot has to consider:
-   How do I move all the joints in my arm (shoulder, elbow, wrist) in a coordinated way?
-   How do I avoid hitting the table, or myself, on the way to the cup?
-   How do I generate a smooth, stable path for the arm to follow?

This is the problem of **Motion Planning**. Once a plan is made, a **Controller** is needed to execute it, ensuring the physical motors follow the planned path.

## Motion Planning: From A to B

Motion Planning is the process of finding a valid sequence of states (e.g., joint angles) to move a robot from a start state to a goal state, while obeying certain constraints.

The most common constraints are:
-   **Collision Avoidance**: The robot must not collide with itself or with any known obstacles in its environment.
-   **Joint Limits**: The robot cannot move its joints beyond their physical limits.
-   **Kinematics**: The plan must be achievable given the robot's physical structure (its "kinematic chain").

In the context of Isaac Sim and ROS 2, a popular tool for motion planning is **MoveIt 2**. While we won't implement it from scratch in this chapter, it's important to understand how it works conceptually.

A typical motion planning pipeline with MoveIt 2 looks like this:
1.  **Goal Request**: An application node (e.g., a behavior tree) sends a goal to the MoveIt 2 `move_group` node. The goal is typically a desired 3D pose for the robot's end-effector (its hand or gripper). For example: "move the gripper to these coordinates with this orientation."
2.  **Planning**: The `move_group` node takes this 3D goal and uses a planning algorithm (like RRT* or OMPL) to find a valid path in "joint space". It computes a time-parameterized trajectory—a full sequence of joint angles that the arm must follow over time to reach the goal without collisions.
3.  **Execution**: This trajectory is then sent to a **controller** node, which is responsible for making the physical or simulated robot execute the plan.

## Controllers: Executing the Plan

A motion plan is just a list of desired joint angles. A controller's job is to turn that plan into reality by sending the correct commands to the motors.

### PID Controllers
The most fundamental type of controller is a **PID (Proportional-Integral-Derivative) controller**. It's a feedback control loop that continuously calculates the difference (the "error") between a desired state and the current, measured state, and applies a correction based on three terms:
-   **Proportional (P)**: The correction is proportional to the current error. The bigger the error, the bigger the correcting force.
-   **Integral (I)**: The correction is proportional to the accumulated error over time. This helps eliminate small, steady-state errors.
-   **Derivative (D)**: The correction is proportional to the rate of change of the error. This helps to dampen oscillations and prevent the controller from overshooting the target.

In our robot arm, each joint would have its own PID controller. The controller would constantly compare the desired joint angle (from the motion plan) with the actual joint angle (from an encoder sensor) and calculate the correct motor torque to apply to reduce the error to zero.

### Impedance Control
For tasks that involve physical contact, like pushing a door or wiping a table, simple PID control isn't enough. If the robot is rigidly trying to follow a specific path, but the door doesn't move as expected, the motors will apply more and more force, potentially damaging the robot or the door.

**Impedance Control** is a more advanced technique where the robot's end-effector is programmed to behave like a spring-damper system. Instead of controlling the arm's *position*, you control its *impedance*—its resistance to being moved. This makes the robot "compliant". When it pushes against the door, instead of applying infinite force, it will "give way" slightly, just like a spring would. This allows for safe and stable physical interaction with the environment.

## Trajectory Generation in Isaac Sim

Isaac Sim, with its PhysX engine, provides powerful tools for generating and executing trajectories. Using the Python scripting API, you can command a robot's joints directly.

A common workflow is to:
1.  **Get the current joint positions**.
2.  **Define a target set of joint positions** (the goal).
3.  Use an internal Isaac Sim function to generate a smooth trajectory between the current and target positions.
4.  Command the robot's joint controllers to execute this trajectory.

Isaac Sim provides built-in joint controllers that can operate in different modes, such as position control (like a PID controller) or velocity control.

---
## Exercise: Make a Robot Arm Pick an Object

In this exercise, you'll use Isaac Sim's Python scripting to make a simple robot arm move to a target and "pick" an object.

1.  **Set Up the Scene**:
    -   Launch Isaac Sim.
    -   From the "Content" window, load a pre-built robot arm model. The **Franka Emika (Panda)** arm is an excellent choice and is included with Isaac Sim.
    -   Place a `Cube` on a simple ground plane in front of the robot arm.
2.  **Create a Python Script**:
    -   Isaac Sim can be controlled by live Python scripts. Open the Script Editor (`Window -> Script Editor`).
3.  **Get Handles to the Robot and Objects**:
    -   In your script, you'll first need to get references to the objects in your scene, including the robot's joints and the cube.
    ```python
    from omni.isaac.core.objects import cuboid
    from omni.isaac.core.articulations import articulation_view
    
    # Create an ArticulationView to control the robot
    robot_view = articulation_view.ArticulationView(prim_paths_expr="/World/Franka", name="franka_view")
    
    # Create a Cuboid view for the cube
    cube_view = cuboid.CuboidView(prim_paths_expr="/World/Cube", name="cube_view")
    ```
4.  **Define a Target Position**:
    -   Get the current position of the cube. This will be your target.
    -   You'll need to calculate a target pose for the robot's *end-effector* that is slightly above the cube.
5.  **Plan and Execute the Motion**:
    -   For this exercise, we will skip the complex part of inverse kinematics (calculating joint angles from a 3D pose). Instead, you can manually find a set of joint angles that places the arm near the cube.
    -   Get the initial joint positions of the robot arm.
    -   Define a `target_joint_positions` list with the angles you want the robot to move to.
    -   Use the `ArticulationView` API to command the robot to move to the target positions.
    ```python
    # Example of commanding joints
    # This is a simplified call; the actual API may differ slightly
    robot_view.apply_action(
        robot_view.get_joint_actions_from_positions(target_joint_positions)
    )
    ```
6.  **"Pick" the Object**:
    -   Once the arm has moved to the object, you can simulate a "pick" by "grabbing" the object. The easiest way to do this in a script is to disable gravity on the cube and attach it to the robot's end-effector link.
7.  **Lift the Object**:
    -   Define a new set of target joint positions that raises the arm.
    -   Command the arm to move to this new position.
8.  **Verify**:
    -   When you run your script in Isaac Sim, you should see the Franka arm move from its starting position to the cube, and then lift upwards, carrying the cube with it.
