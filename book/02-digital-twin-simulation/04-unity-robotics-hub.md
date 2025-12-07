---
sidebar_position: 4
---

# Chapter 4: Unity Robotics Integration

Gazebo is our workhorse for physics simulation, but when it comes to creating visually stunning, photorealistic environments for training AI, or for creating compelling demos, the Unity game engine is king. But how do we connect a high-end game engine to our ROS 2 ecosystem? The answer is the **Unity Robotics Hub**.

## The Unity Robotics Hub

The [Unity Robotics Hub](https://github.com/Unity-Technologies/Unity-Robotics-Hub) is a set of open-source packages developed by Unity Technologies to specifically support robotics simulation. These packages provide the essential bridge that allows a Unity simulation to communicate with a ROS 2 system as if it were just another ROS node.

The Hub consists of several key components, but the most important one for us is the **ROS-TCP-Connector**.

## ROS–Unity Communication via TCP

Unlike Gazebo, which has a deep, native integration with ROS, Unity communicates with ROS over a standard network protocol: TCP.

The ROS-TCP-Connector package works in two parts:
1.  **A Unity-side C# package**: You import this into your Unity project. It provides the C# scripts and components necessary for Unity game objects to send and receive ROS messages.
2.  **A ROS-side Python package**: This package runs a "TCP Endpoint" node in your ROS environment. This node acts as a bridge, listening for connections from a Unity instance and translating messages between the ROS 2 network and the Unity TCP connection.

Here's how the communication flows for a camera sensor:
1.  In your Unity scene, you have a virtual camera attached to your robot model.
2.  You add a `ROS Publisher` C# script (from the Robotics Hub) to this camera object. You configure this script to publish on a topic, say `/unity/image_raw`, with a message type of `sensor_msgs/Image`.
3.  On your ROS machine, you run the `ros_tcp_endpoint` node.
4.  When you press "Play" in the Unity Editor, the C# script connects to the ROS TCP endpoint.
5.  The Unity camera renders an image, the C# script serializes it into a ROS `Image` message, and sends it over the TCP connection.
6.  The `ros_tcp_endpoint` node receives the TCP packet, deserializes it, and then re-publishes it as a standard ROS 2 message onto the `/unity/image_raw` topic.
7.  Any other ROS 2 node can now subscribe to `/unity/image_raw` and receive the images from Unity, completely unaware that they are coming from a game engine instead of Gazebo or a real camera.

The process for controlling the robot is the exact reverse: a ROS node publishes a `Twist` or `JointTrajectory` message, the endpoint node converts it to a TCP packet, and a `ROS Subscriber` script in Unity receives it and applies the forces or joint angles to the robot model in the Unity scene.

This architecture provides a clean and robust separation. The ROS system handles the robot's "brain" (planning, control, AI), while Unity handles the "world" (photorealistic rendering, complex environments).

## Why Use Both Gazebo and Unity?

You might wonder why we would use both simulators. They are often used for different stages of the development pipeline.

-   **Stage 1: Dynamics & Control (Gazebo)**
    -   First, we use Gazebo to develop and tune the core physics-based behaviors. Can the robot balance? Can its joints move correctly? Is the walking controller stable? Gazebo's high-fidelity physics is perfect for this.

-   **Stage 2: Perception & AI Training (Unity)**
    -   Once the basic controllers are working, we move to Unity. Here, we can place the robot in a vast, photorealistic world. We can simulate different lighting conditions, textures, and object types. This is the ideal environment for training a vision-based AI model to recognize objects or navigate a cluttered room. The variety and realism of the data from Unity help the AI model generalize better to the real world.

-   **Stage 3: End-to-End Test**
    -   Finally, we can run the entire system together. The AI model trained in Unity runs as a ROS node, processing camera feeds from the Unity simulation. Its output (e.g., "I see a cup at position X") is fed to a motion planner (validated in Gazebo), which generates a trajectory that is sent back to Unity to be visualized.

---
## Exercise: Build a Unity Scene & Control a Robot from ROS

In this exercise, you'll set up a basic Unity project and use a ROS 2 node to control an object within the Unity scene.

1.  **Install Unity**: Download and install Unity Hub and the latest recommended Unity Editor version.
2.  **Create a New Unity Project**: Create a new 3D project.
3.  **Install Unity Robotics Hub**: Follow the official installation instructions to add the necessary packages (like `ROS-TCP-Connector`) to your Unity project via the Package Manager.
4.  **Create a Simple Scene**:
    -   Add a `Plane` to act as the ground.
    -   Add a `Cube` to act as your "robot".
    -   In the Unity menu, go to `Robotics -> ROS Settings` and configure the connection to point to your ROS machine's IP address.
5.  **Create a ROS Subscriber in Unity**:
    -   Create a new C# script called `RosSubscriberExample`.
    -   In this script, use the Unity Robotics Hub API to subscribe to a ROS topic called `/unity_command` of type `std_msgs/String`.
    -   In the message callback, log the received message to the Unity console (`Debug.Log(message.data)`).
    -   Attach this script to the `Cube` object in your scene.
6.  **Run the System**:
    -   In your ROS 2 workspace, run the ROS TCP Endpoint node:
        ```bash
        ros2 run ros_tcp_endpoint default_server_endpoint
        ```
    -   Press the "Play" button in the Unity Editor. You should see a log message in the ROS terminal indicating that a Unity instance has connected.
    -   In another ROS 2 terminal, use the command-line publisher to send a message:
        ```bash
        ros2 topic pub /unity_command std_msgs/msg/String "{data: 'Hello from ROS 2!'}"
        ```
7.  **Verify**: Check the Unity Editor's console window. You should see the message "Hello from ROS 2!" printed there.

This exercise validates the two-way communication link. You have successfully sent a command from a standard ROS 2 tool into the heart of a Unity simulation. The next step, which you can explore on your own, is to have the C# script move the cube's position based on the received message, closing the control loop.
