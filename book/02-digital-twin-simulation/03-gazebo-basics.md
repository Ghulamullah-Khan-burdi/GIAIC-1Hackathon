---
sidebar_position: 3
---

# Chapter 3: Gazebo Simulation Basics

Having a URDF file is like having a blueprint for your robot. Now, we need a factory to build it and a world for it to live in. That factory and world is **Gazebo**. Gazebo is the premier physics simulator in the ROS ecosystem, and it's where our digital twin will first come to life.

## From URDF to a Simulated World

Gazebo doesn't use URDFs directly. It has its own format called **SDF (Simulation Description Format)**. Fortunately, Gazebo comes with a built-in parser that can convert a URDF into an SDF model on the fly.

The process of getting your robot into Gazebo involves three main steps:
1.  **Have a valid URDF**: The robot description we created in the last chapter.
2.  **Create a Launch File**: As we saw in Module 1, launch files are how we start complex systems. We'll create one to start the Gazebo simulator and spawn our robot model into it.
3.  **Create a World File (Optional)**: By default, Gazebo loads an empty, blank world. You can also create a `.world` file that defines the environment, including ground planes, walls, lighting, and other objects.

## The Gazebo Launch File

Let's create a launch file that starts Gazebo and loads the torso model we designed in the last chapter's exercise. This file would go in the `launch/` directory of your `my_robot_description` package.

```python
# launch/gazebo.launch.py
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    # Get the path to the Gazebo ROS package
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')
    
    # Get the path to our robot description package
    pkg_my_robot_description = get_package_share_directory('my_robot_description')

    # Include the Gazebo launch file
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gazebo.launch.py')
        )
    )

    # The node that spawns our robot model from the URDF file
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description', # The topic that contains the URDF
            '-entity', 'my_humanoid_torso' # The name of the entity in Gazebo
        ],
        output='screen'
    )
    
    # A node that publishes the robot's state from Gazebo to ROS topics
    # This allows RViz and other tools to see the robot's joint states
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': os.path.join(pkg_my_robot_description, 'urdf', 'torso.urdf.xacro')}]
    )

    return LaunchDescription([
        gazebo,
        robot_state_publisher,
        spawn_entity,
    ])
```

This launch file does three things:
1.  It includes the main `gazebo.launch.py` from the `gazebo_ros` package, which starts the Gazebo server and a graphical client.
2.  It starts the `robot_state_publisher`. This is a crucial utility node that reads the URDF and listens to the robot's joint states (published by Gazebo) and then broadcasts the 3D poses of all the robot's links. This is what allows RViz to visualize the robot correctly.
3.  It runs the `spawn_entity.py` script. This script waits for the full URDF to be published on the `/robot_description` topic and then calls the Gazebo service `/spawn_entity` to add the robot to the simulation.

## Applying Physics: Gravity and Joints

When you run the launch file, Gazebo will load your `torso.urdf.xacro`. It will:
- Read the `<inertial>` tag for each link to understand its mass and inertia.
- Apply gravity to every link that has mass.
- Read the `<joint>` tags to create constraints between the links. A `revolute` joint will be simulated as a hinge. A `fixed` joint will be simulated as a rigid weld.

If you modeled your robot correctly, it should appear in the Gazebo window, and if it's unbalanced, it will immediately fall over! This is a good sign—it means the physics are working.

## Adding and Interfacing with Sensors

As we saw in the last chapter, you can add `<sensor>` tags to your URDF within a `<gazebo>` block. When Gazebo loads the model, it will activate the corresponding sensor plugin.

For example, if you added an IMU sensor plugin to your robot's torso link, the `gazebo_ros_imu_sensor` plugin would:
1.  Access Gazebo's internal physics state for the torso link.
2.  Simulate the readings of a real IMU based on the link's simulated acceleration and angular velocity, even adding a little bit of simulated noise.
3.  Publish that data as a `sensor_msgs/msg/Imu` message onto a ROS topic (e.g., `/imu/data`).

From the perspective of the rest of your ROS system, there is **no difference** between the data coming from the simulated IMU in Gazebo and the data that would come from a real IMU driver. This is the power of simulation. You can develop your `/balance_controller` node using the simulated sensor, and it will work the same way with the physical sensor.

---
## Exercise: Make a Humanoid Stand and Balance

This exercise is challenging and brings together everything we've learned so far. You will create a simple robot with legs and a controller that tries to keep it from falling over.

1.  **Extend your URDF**:
    -   Start with the `torso.urdf.xacro` from the last exercise.
    -   Add two more links for an upper leg (`thigh`) and lower leg (`shin`) for each leg.
    -   Add `revolute` joints for a `hip_joint` and a `knee_joint` for each leg.
    -   This is a significant amount of URDF! Be patient and methodical.
2.  **Create a Balance Controller Node**:
    -   Create a new Python node called `balance_controller.py`.
    -   This node should subscribe to an `/imu/data` topic to get the robot's orientation.
    -   It should publish to a `/joint_commands` topic (you can use a simple `std_msgs/msg/Float64MultiArray` for this).
    -   **The Logic (Simplified PID Controller)**:
        -   Read the orientation from the IMU. Let's focus on the `pitch` (forward/backward tilt).
        -   If the robot is tilting forward (positive pitch), send a command to the hip and knee joints to bend them slightly, moving the center of mass backward.
        -   If the robot is tilting backward (negative pitch), send a command to straighten them, moving the center of mass forward.
        -   The command you send should be proportional to the error (the amount of tilt). This is the "P" in a PID controller (Proportional-Integral-Derivative).
3.  **Create a Gazebo World**:
    -   Create a simple `.world` file with a ground plane and basic lighting.
4.  **Update your Launch File**:
    -   Create a launch file that:
        -   Starts Gazebo and loads your world file.
        -   Spawns your new, full-legged humanoid URDF.
        -   Starts your `balance_controller.py` node.

When you run your launch file, your robot will likely fall over immediately. Your task is to **tune the controller**: adjust the values you are sending to the motors in your `balance_controller.py` until the robot can successfully stand and balance on its own for at least a few seconds. This is a classic robotics problem and a major milestone.
