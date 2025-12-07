---
sidebar_position: 3
---

# Chapter 3: Robot Sensors & Motor Control Pipelines

A robot is blind, deaf, and numb without its sensors. A robot that cannot move is just a fancy sculpture. In this chapter, we'll bridge the gap between the digital world of ROS and the physical world by exploring how a robot perceives its environment and enacts the decisions made by its software.

We will focus on the concept of a **control pipeline**: the flow of information from sensing the world to acting upon it.

## Common Sensors in Humanoid Robotics

While there are hundreds of types of sensors, a few are fundamental to nearly every humanoid robot.

### 1. Inertial Measurement Unit (IMU)
- **What it is**: An IMU is the robot's sense of balance. It's a small chip that combines multiple sensors, typically an **accelerometer** (measures linear acceleration) and a **gyroscope** (measures angular velocity).
- **Why it's critical**: For a bipedal robot, the IMU is the single most important sensor for staying upright. It constantly measures the robot's orientation (roll, pitch, yaw) and acceleration. The `/balance_controller` node we imagined in Chapter 1 would be a primary consumer of IMU data.
- **ROS Message Type**: The data is typically published on a topic (e.g., `/imu/data`) using the `sensor_msgs/msg/Imu` message type, which has fields for orientation, angular velocity, and linear acceleration.

### 2. Cameras
- **What it is**: The robot's eyes. This can range from a simple webcam to a sophisticated stereo camera (two cameras side-by-side) that can perceive depth.
- **Why it's critical**: Vision is essential for navigating complex environments, identifying objects, recognizing faces, and interacting with the world. The raw data from a camera is the input to AI models for perception.
- **ROS Message Type**: Images are published on topics (e.g., `/camera/image_raw`) using the `sensor_msgs/msg/Image` message type.

### 3. Light Detection and Ranging (LIDAR)
- **What it is**: A LIDAR sensor spins around, shooting out laser beams and measuring the time it takes for them to bounce back. This creates a 2D or 3D "point cloud" of the surrounding environment.
- **Why it's critical**: LIDAR provides a highly accurate map of the robot's surroundings, making it indispensable for navigation and obstacle avoidance. It's how the robot "sees" the layout of a room.
- **ROS Message Type**: The point cloud data is published on a topic (e.g., `/scan` or `/points`) using `sensor_msgs/msg/LaserScan` (for 2D) or `sensor_msgs/msg/PointCloud2` (for 3D).

## How Sensors Send Data into ROS Topics

A sensor rarely connects directly to the main robot computer and starts publishing to a topic. The process usually involves a **driver node**.

1.  **Hardware Connection**: The physical sensor is connected to the robot's computer, often via USB, Ethernet, or a specialized internal bus.
2.  **Driver Node**: A specific ROS node, the "driver," is responsible for communicating with the hardware. It understands the sensor's specific protocol (the language the hardware speaks).
3.  **Data Conversion & Publishing**: The driver reads the raw data from the sensor, converts it into a standard ROS message type (like `Imu` or `Image`), and then **publishes** it onto a well-defined topic.

This abstraction is powerful. The rest of the ROS system doesn't need to know *how* to talk to the specific camera model the robot is using; it just needs to subscribe to the `/camera/image_raw` topic. You can swap out the camera hardware for a different model, and as long as the new driver publishes to the same topic, the rest of your software doesn't need to change at all.

## Controlling Motors Using ROS

Getting information *out* to the motors follows a similar, but reversed, pipeline. You don't just send a "move forward" command. You need to be precise.

A typical motor control pipeline:
1.  **High-Level Goal**: A behavior node (e.g., `/navigation_planner`) decides on a high-level goal, like "walk forward at 0.5 m/s".
2.  **Controller Node**: This goal is sent to a controller node (e.g., `/walking_controller`). This node performs complex calculations to determine the exact sequence of joint angles and velocities needed to achieve the walking motion.
3.  **Publishing Motor Commands**: The controller node publishes these precise commands to a topic, for example, `/joint_motor_commands`. The message might be a custom type, but often it's something like `trajectory_msgs/msg/JointTrajectory`, which specifies a sequence of positions, velocities, and accelerations for each joint.
4.  **Hardware Driver**: A low-level driver node subscribes to `/joint_motor_commands`. Its job is to translate these desired joint states into the low-level electrical signals (e.g., PWM signals) that the physical motor controllers understand.

This creates a clean separation of concerns. The high-level planner doesn't need to know about motor physics, and the motor driver doesn't need to know about the robot's overall goal.

## The Full Pipeline: A Simple Example

Let's trace the data flow for a simple balancing robot:

1.  The `/imu_driver` node reads data from the IMU hardware.
2.  It publishes a `sensor_msgs/msg/Imu` message to the `/imu/data` topic.
3.  The `/balance_controller` node is subscribed to `/imu/data`. When it receives a message, it sees the robot is tilting slightly forward.
4.  The controller calculates that to counteract the tilt, the robot's hip and ankle motors need to move by a specific angle.
5.  The `/balance_controller` publishes a `trajectory_msgs/msg/JointTrajectory` message to the `/joint_commands` topic.
6.  The `/motor_driver` node is subscribed to `/joint_commands`. It receives the message and translates the desired joint angles into the correct electrical signals for the hip and ankle motors.
7.  The motors move, and the robot returns to a balanced state.

This entire loop might run hundreds of times per second. This is a **control loop**, and it is the fundamental principle behind almost all robotic actions.

---
## Exercise: Simulate a Simple IMU-Controlled Robot

For this exercise, you will create two nodes to simulate a piece of this control loop.

1.  **`simulated_imu_node`**:
    - This node will simulate a robot that is slowly tipping over.
    - Create a publisher on a topic named `/imu_tilt`.
    - Every 0.1 seconds, publish a floating-point number that starts at 0.0 and increases by 0.01 each time, simulating the robot's tilt angle in degrees.
    - Use the `std_msgs/msg/Float64` message type.

2.  **`tilt_controller_node`**:
    - This node will act as the controller.
    - Create a subscriber to the `/imu_tilt` topic.
    - In your callback function, check the received tilt angle.
    - If the angle is greater than 5.0 degrees, print a message: `WARNING: Tilt angle (X.XX) exceeded threshold. Sending correction command.`
    - If the angle is less than or equal to 5.0, print `INFO: Robot is stable. Tilt: (X.XX)`.

This exercise mimics how a real balance controller would monitor a sensor and decide when an action is necessary. In a real robot, instead of printing a message, the controller would publish a command to a motor.
