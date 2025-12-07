---
sidebar_position: 4
---

# Chapter 4: ROS 2 Actions & Navigation Basics

We've seen how Topics are great for continuous data streams and Services are perfect for quick request/response interactions. But what about tasks that take a long time to complete, like "navigate to the kitchen"?

You don't want to use a Service for this, because the client would be stuck waiting for the entire navigation to finish before it gets a response. What if you want to cancel the goal mid-journey? Or get updates on how far along the robot is?

For these long-running, goal-oriented tasks, ROS 2 provides a third communication method: **Actions**.

## What Are Actions?

An Action is like a more sophisticated version of a Service. It allows a client node to send a goal to a server node, but with three key differences:

1.  **Feedback**: The server can send a continuous stream of feedback to the client while it is working on the goal.
2.  **Cancellable**: The client can send a request to cancel the goal at any time. The server can then attempt to stop its work and confirm the cancellation.
3.  **Asynchronous**: The client doesn't have to wait for the goal to be finished. It can submit the goal and then continue with its own logic, processing the feedback and final result via callbacks.

An Action is composed of three parts:
- **Goal**: What the client wants the server to do (e.g., "navigate to pose X").
- **Result**: What the server sends back when the goal is complete (e.g., "succeeded" or "failed").
- **Feedback**: Periodic updates from the server during execution (e.g., "current distance to goal is 5.2 meters").

For a humanoid robot, Actions are used everywhere:
- "Walk to the kitchen."
- "Pick up the red cube."
- "Wave your hand for 5 seconds."
- "Scan the room to build a map."

## The Humanoid Navigation Pipeline

Arguably the most important and complex Action-based system in mobile robotics is the **navigation stack**. In ROS 2, this is called **Nav2**. It's a highly configurable system of nodes that, together, allow a robot to navigate from its current position to a goal position safely and efficiently.

While the original ROS 1 navigation stack was often referred to as `move_base`, Nav2 is the modern equivalent, redesigned for ROS 2 with more flexibility and robustness.

The Nav2 system is complex, but it can be broken down into a few key conceptual layers:

![Nav2 Simplified Diagram](../static/img/nav2_diagram.png)
*(Note: You will need to create and place an image with this name for it to render)*

1.  **Map Server**: This node is responsible for loading and serving the map of the environment. The map is usually created beforehand during a mapping phase.
2.  **Localization (AMCL)**: The robot needs to know where it is on the map. The **Adaptive Monte Carlo Localization (AMCL)** node takes in sensor data (like from a LIDAR) and compares it to the map to estimate the robot's current position and orientation (its "pose").
3.  **Global Planner**: When you send a goal to Nav2 (e.g., via a UI like RViz), the Global Planner is the first to act. It looks at the whole map and finds the best *overall* path from the robot's current location to the goal, avoiding known obstacles on the map. It's like getting driving directions from Google Maps before you start your car.
4.  **Local Planner (Controller)**: The Global Planner's path is just a rough guide. The Local Planner (often called a "controller" in Nav2) is what does the real-time work. It looks at a small window of the global path and the immediate sensor data (for new obstacles like a person walking by). Its job is to generate the actual velocity commands (`cmd_vel`) to send to the robot's motors to follow the global path while avoiding immediate obstacles. It's like the driver of the car, making small steering adjustments to stay on the road and avoid hitting things.
5.  **Behavior Trees**: In Nav2, the overall logic is controlled by Behavior Trees (BTs). These are sophisticated state machines that orchestrate all the other components, handling things like planning, obstacle avoidance, and recovery behaviors (e.g., what to do if the robot gets stuck).

When you "send a goal" to Nav2, you are using a ROS 2 Action. The Nav2 server provides an Action called `/navigate_to_pose`.
- **Goal**: The target pose (x, y, orientation) you want the robot to reach.
- **Feedback**: The robot's current distance to the goal, time elapsed, etc.
- **Result**: A confirmation that the robot successfully reached the goal or a message indicating why it failed.

---
## Exercise: Sending a Point-to-Point Command

We won't build the entire Nav2 stack from scratch, as it's a massive undertaking. Instead, we'll simulate the highest-level part of the process: sending a goal to an Action server.

For this, we'll use the `turtlesim` simulator again, which conveniently provides an Action server to move the turtle to a specific pose. The action is called `/turtle1/rotate_absolute`.

### 1. Inspect the Action
With `turtlesim` running, open a terminal and list all the actions available in the system:
```bash
ros2 action list
```
You should see `/turtle1/rotate_absolute`.

You can also see the structure of the Action:
```bash
ros2 action info /turtle1/rotate_absolute
```
This will tell you it's of type `turtlesim/action/RotateAbsolute`.

### 2. Run the Action Client
ROS 2 provides a simple command-line tool to send a goal to an Action server. Open a new terminal and run the following command. This command tells the turtle to rotate to an absolute orientation of 1.57 radians (90 degrees). The `--feedback` flag tells the tool to print the feedback it receives.

```bash
ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 1.57}" --feedback
```

### 3. Observe the Output
You will see a flurry of activity in your terminal:
- The terminal will first tell you it's waiting for the action server.
- Once connected, it will send the goal.
- You will then see a stream of **feedback** messages, showing the `remaining` angular distance.
- Finally, you will see the **result**: `delta`, the total angle traveled.
- In the `turtlesim` window, you will see the turtle rotate to face directly upwards and then stop.

This exercise demonstrates the full lifecycle of an Action: sending a goal, receiving continuous feedback, and getting a final result. This is the exact same mechanism you would use to tell a full-sized humanoid robot to navigate to the other side of a room.
