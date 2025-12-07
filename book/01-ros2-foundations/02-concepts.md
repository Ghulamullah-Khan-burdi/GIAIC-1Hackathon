---
sidebar_position: 2
---

# Chapter 2: Nodes, Topics, Services & Parameters

In the last chapter, you saw two ROS 2 nodes working together. But how did they find each other? How did they know what kind of information to exchange? This is all managed by the **ROS Graph**.

## The ROS Graph: Visualizing the Nervous System

The "Graph" is a concept that describes the network of all the nodes in your system and how they are connected. It's a map of your robot's nervous system. ROS 2 provides tools to visualize and inspect this graph, which is essential for debugging.

Let's revisit the `turtlesim` example. If you have it running (if not, run the two commands from Chapter 1 again), open a **third terminal** and run the following command:

```bash
rqt_graph
```

A window will pop up showing you the live ROS Graph. It should look something like this:

![RQT Graph for Turtlesim](../static/img/rqt_graph_turtlesim.png)
*(Note: You will need to create and place an image with this name for it to render)*

This visualization tells us:
- There are two nodes: `/turtlesim` and `/teleop_turtle`.
- The `/teleop_turtle` node is publishing data to the `/turtle1/cmd_vel` topic.
- The `/turtlesim` node is subscribing to that same topic.

The ovals are nodes, and the square is the topic connecting them. The arrow shows the direction of data flow. `rqt_graph` is one of the most powerful debugging tools in ROS.

## Writing Your First ROS 2 Node (Python)

Let's get our hands dirty and write some code. We will create two Python nodes:
1.  A **publisher** node that simulates a sensor, periodically broadcasting a "Hello World" message with a counter.
2.  A **subscriber** node that listens for these messages and prints them to the console.

### 1. Creating a Workspace and Package
First, we need a place for our code to live. ROS 2 uses a structured **workspace** and **package** system.

In your home directory, create a new workspace and a `src` directory inside it:
```bash
mkdir -p ros2_ws/src
cd ros2_ws/src
```

Now, create a new package. We'll call it `my_first_package`.
```bash
ros2 pkg create --build-type ament_python my_first_package
```
This creates a directory with all the necessary files for a Python-based ROS 2 package.

### 2. The Publisher Node

Inside your new package (`ros2_ws/src/my_first_package/my_first_package/`), create a new file named `my_publisher.py`:

```python
# my_publisher.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HelloWorldPublisher(Node):
    def __init__(self):
        super().__init__('hello_world_publisher')
        self.publisher_ = self.create_publisher(String, 'hello_world', 10)
        self.timer_ = self.create_timer(0.5, self.publish_message)
        self.counter_ = 0
        self.get_logger().info('Hello World Publisher has been started.')

    def publish_message(self):
        msg = String()
        msg.data = f'Hello World: {self.counter_}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.counter_ += 1

def main(args=None):
    rclpy.init(args=args)
    publisher = HelloWorldPublisher()
    rclpy.spin(publisher)
    publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```
**Code Breakdown:**
- We import the necessary libraries, including the `String` message type from `std_msgs`.
- We create a class `HelloWorldPublisher` that inherits from `Node`.
- In the `__init__` method, we create a publisher on the `hello_world` topic, which will send `String` messages. We also create a timer that calls `publish_message` every 0.5 seconds.
- `publish_message` creates a `String` message, fills it with data, and publishes it.
- The `main` function initializes ROS, creates an instance of our node, and `rclpy.spin()` keeps it running until you close it (e.g., with Ctrl+C).

### 3. The Subscriber Node
In the same directory, create `my_subscriber.py`:

```python
# my_subscriber.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HelloWorldSubscriber(Node):
    def __init__(self):
        super().__init__('hello_world_subscriber')
        self.subscription = self.create_subscription(
            String,
            'hello_world',
            self.message_callback,
            10)
        self.get_logger().info('Hello World Subscriber has been started.')

    def message_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    subscriber = HelloWorldSubscriber()
    rclpy.spin(subscriber)
    subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```
**Code Breakdown:**
- This is very similar, but instead of a publisher or timer, we create a `subscription`.
- We subscribe to the `hello_world` topic.
- Whenever a message is published on that topic, our `message_callback` function is automatically called with the message content (`msg`).

### 4. Building and Running
Before we can run our nodes, we need to tell ROS how to build and find them. Open `setup.py` in the root of `my_first_package` and add the `entry_points` to your `console_scripts`:

```python
# setup.py
...
setup(
    ...
    entry_points={
        'console_scripts': [
            'my_publisher = my_first_package.my_publisher:main',
            'my_subscriber = my_first_package.my_subscriber:main',
        ],
    },
)
```
Now, navigate to the root of your workspace (`cd ~/ros2_ws`) and build it:
```bash
colcon build
```
Once the build is finished, source the local setup file. **This is a critical step!**
```bash
source install/local_setup.bash
```
Now, open two terminals. In each, source the setup file again.

**Terminal 1:** Run the publisher.
```bash
ros2 run my_first_package my_publisher
```

**Terminal 2:** Run the subscriber.
```bash
ros2 run my_first_package my_subscriber
```
You should see the publisher printing what it's sending, and the subscriber printing what it's hearing! You have successfully created your first custom publisher and subscriber.

## Parameters: The Robot's Control Knobs

What if you wanted to change the `Hello World` message without rewriting and rebuilding the code? For this, we use **Parameters**. Parameters are configuration values for a node that can be set from the command line, launch files, or other nodes.

Let's modify the publisher to use a parameter.

```python
# my_publisher.py (updated version)
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HelloWorldPublisher(Node):
    def __init__(self):
        super().__init__('hello_world_publisher')
        
        # Declare the parameter
        self.declare_parameter('my_message', 'Hello')
        
        self.publisher_ = self.create_publisher(String, 'hello_world', 10)
        self.timer_ = self.create_timer(0.5, self.publish_message)
        self.counter_ = 0
        self.get_logger().info('Hello World Publisher has been started.')

    def publish_message(self):
        # Get the parameter value
        my_message = self.get_parameter('my_message').get_parameter_value().string_value
        
        msg = String()
        msg.data = f'{my_message}: {self.counter_}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.counter_ += 1

# ... main function stays the same ...
```
Rebuild your workspace (`colcon build`). Now, when you run the node, you can set the parameter from the command line:

```bash
ros2 run my_first_package my_publisher --ros-args -p my_message:="Greetings from Earth"
```
Your subscriber will now print "Greetings from Earth: 0", "Greetings from Earth: 1", and so on. This is incredibly powerful for tuning robot behavior, like changing a motor's speed or a sensor's sensitivity, without ever touching the source code.

---
## Exercise: Build a Simple Robotic Pipeline

Now it's your turn. Create a new package and three nodes:
1.  **`sensor_node`**: Publishes a floating-point number to a topic called `/sensor_data` every second. This simulates a distance sensor reading.
2.  **`controller_node`**: Subscribes to `/sensor_data`. If the sensor value is less than 1.0, it should print "DANGER: Object is too close!". Otherwise, it should print "Status: Clear".
3.  **`motor_node`**: This node doesn't need to do anything complex yet. Just create a subscriber to a topic called `/motor_command` and have it log any message it receives. This prepares you for the next stage where the controller will send commands to the motor.

This exercise simulates a basic but complete robotic control loop: a sensor produces data, a controller makes a decision, and a motor is ready to receive a command.
