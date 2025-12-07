---
sidebar_position: 5
---

# Chapter 5: Launch Files & Package Architecture

So far, we've been running each ROS 2 node in its own terminal. This is fine for one or two nodes, but a real humanoid robot might have 20, 50, or even 100 nodes. Starting them all manually is not just tedious—it's impossible to manage.

The ROS 2 solution to this problem is the **Launch System**. A launch file is a script that can start and configure a whole collection of nodes, and even other launch files, with a single command.

## Why We Need Launch Files

Launch files give us superpowers for managing complex systems:
- **Automation**: Start an entire robot's worth of software with one line in the terminal.
- **Configuration**: Set parameters for all your nodes in one place. This is perfect for creating different configurations for the real robot vs. the simulator.
- **Lifecycle Management**: The launch system can automatically restart nodes if they crash, ensuring your robot is robust to failures.
- **Modularity**: You can have a main launch file that includes smaller launch files from different packages, allowing you to build up complex systems from smaller, reusable parts.

## ROS 2 Package Architecture Recap

Before we write a launch file, let's remember the structure of a ROS 2 package, which we created in Chapter 2.
```
ros2_ws/
└── src/
    └── my_first_package/
        ├── my_first_package/
        │   ├── my_publisher.py
        │   └── my_subscriber.py
        ├── resource/
        │   └── my_first_package
        ├── test/
        ├── package.xml
        └── setup.py
        └── setup.cfg
```
A launch file is typically placed in a new directory, `launch/`, at the root of the package (the same level as `setup.py`).

## Writing a Python Launch File

While ROS 2 also supports XML and YAML launch files, the most powerful and flexible format is Python. This allows you to use programming logic (loops, conditionals) to define your system.

Let's create a launch file that starts our publisher and subscriber nodes from Chapter 2.

**1. Create the Launch Directory**
Inside your `my_first_package` directory, create a `launch` folder:
```bash
cd ~/ros2_ws/src/my_first_package
mkdir launch
```

**2. Create the Launch File**
Inside the new `launch` directory, create a file named `hello_world.launch.py`:

```python
# launch/hello_world.launch.py

from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_first_package',
            executable='my_publisher',
            name='hello_world_publisher',
            parameters=[{'my_message': 'Hello from Launch!'}]
        ),
        Node(
            package='my_first_package',
            executable='my_subscriber',
            name='hello_world_subscriber'
        ),
    ])
```

**Code Breakdown:**
- Every Python launch file must have a function called `generate_launch_description()` that returns a `LaunchDescription` object.
- A `LaunchDescription` is simply a list of **Actions** to perform.
- The most common action is `Node`, which tells the launch system to start a ROS 2 node.
- For each `Node`, we specify:
    - `package`: The name of the package the node belongs to.
    - `executable`: The name of the executable we defined in our `setup.py`'s `entry_points`.
    - `name`: We can give the node a specific name within the ROS graph.
    - `parameters`: We can pass a list of parameters to the node, just like we did from the command line!

**3. Tell the Build System About the Launch File**
We need to let `colcon` know that it should install our new launch files. To do this, we need to modify `setup.py`.

```python
# setup.py
import os
from glob import glob
from setuptools import setup

package_name = 'my_first_package'

setup(
    # ... other setup arguments
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # ADD THIS LINE:
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    # ...
)
```
This tells `setuptools` to find all files ending in `.launch.py` in our `launch` directory and install them to the package's `share/launch` directory, which is where ROS 2 looks for them.

**4. Build and Launch**
Now, go to the root of your workspace, build, and source the environment:
```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

Finally, you can run your entire 2-node system with a single command:
```bash
ros2 launch my_first_package hello_world.launch.py
```
You will see the output from both the publisher and subscriber in the same terminal! The system is running just as it did before, but now it's automated. The publisher will also be using the parameter we passed it, printing "Hello from Launch!".

---
## Exercise: Build a Full Launch File

You're now ready to bring it all together.

1.  In the package where you created the exercise nodes from Chapter 3 (`simulated_imu_node` and `tilt_controller_node`), create a new launch file.
2.  In this launch file, add the necessary `Node` actions to start both nodes.
3.  Add a parameter to your `simulated_imu_node` called `tilt_increment` that controls how much the tilt angle increases with each step.
4.  In your launch file, set the `tilt_increment` parameter for the `simulated_imu_node` to a value of `0.02`.
5.  Build your workspace and run your new launch file.
6.  **Verify**: You should see the output from the `tilt_controller_node` logging the robot's stability, and it should start printing the "WARNING" message twice as fast as it did before, because you have doubled the rate of tilt.

This exercise completes the foundation of Module 1. You have now touched every core aspect of creating and running a ROS 2 system: creating packages, writing nodes that communicate via topics, configuring them with parameters, and launching them automatically. You are well on your way to building a real robotic nervous system.
