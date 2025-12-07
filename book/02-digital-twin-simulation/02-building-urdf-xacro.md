---
sidebar_position: 2
---

# Chapter 2: Building a Basic Robot URDF/Xacro

Before we can simulate a robot, we need to describe it. How many limbs does it have? How are they connected? How much do they weigh? Where are the sensors?

The standard format for describing a robot's physical structure in the ROS ecosystem is the **URDF (Unified Robot Description Format)**. URDF is an XML-based format that represents a robot model as a tree of links and joints.

## The Core Components: Links and Joints

A robot model is fundamentally made of two things:

### 1. Links
A **Link** is a rigid part of the robot that has physical properties. Think of it as a bone in the robot's skeleton. Each link has:
- **`visual`**: The shape and appearance of the link. This is what you *see* in a simulation. It's often a 3D mesh file (like `.dae` or `.stl`).
- **`collision`**: The collision geometry of the link. This is what the physics engine *feels*. It's usually a simpler shape (like a cylinder or box) than the visual mesh to make collision calculations faster.
- **`inertial`**: The mass and inertia properties of the link. This tells the physics engine how the link behaves when forces are applied to it. It's defined by the link's mass and its inertia tensor.

Here's a snippet of what a simple link might look like in URDF:
```xml
<link name="torso_link">
  <inertial>
    <mass value="10"/>
    <inertia ixx="0.5" ixy="0.0" ixz="0.0" iyy="0.5" iyz="0.0" izz="0.5"/>
  </inertial>
  <visual>
    <geometry>
      <box size="0.3 0.5 0.8"/>
    </geometry>
  </visual>
  <collision>
    <geometry>
      <box size="0.3 0.5 0.8"/>
    </geometry>
  </collision>
</link>
```

### 2. Joints
A **Joint** connects two links together and defines how they can move relative to each other. It's the "joint" in the robot's skeleton, like an elbow or a knee. Each joint has:
- **`parent`** and **`child`**: The two links that the joint connects. This creates the tree-like structure of the robot.
- **`type`**: The most important property. It defines the kind of motion the joint allows. Common types include:
    - **`revolute`**: A hinge joint that rotates around a single axis (e.g., an elbow). It has defined upper and lower angle limits.
    - **`continuous`**: A joint that can spin continuously, like a wheel.
    - **`prismatic`**: A sliding joint that moves along an axis (e.g., a piston).
    - **`fixed`**: A rigid connection that allows no movement. This is used to fuse two links together.
- **`axis`**: The axis of rotation or translation for revolute and prismatic joints.
- **`origin`**: The pose (position and orientation) of the joint relative to the parent link's origin.

Here's an example of a revolute joint connecting a `torso_link` to an `upper_arm_link`:
```xml
<joint name="shoulder_joint" type="revolute">
  <parent link="torso_link"/>
  <child link="upper_arm_link"/>
  <origin xyz="0.0 -0.3 0.3" rpy="0 0 0"/>
  <axis xyz="0 1 0"/>
  <limit lower="-1.57" upper="1.57" effort="10" velocity="1.0"/>
</joint>
```

## Making URDFs Better: Xacro

Writing a full humanoid URDF by hand is incredibly repetitive. You might have two legs that are almost identical, or you might want to define constants for sizes and masses that you can easily change later.

This is where **Xacro (XML Macros)** comes in. Xacro is a macro language that lets you create more modular and readable URDF files. With Xacro, you can:
- **Create constants**: Define a property like `<xacro:property name="arm_mass" value="2.5" />` and then use `${arm_mass}` throughout your file.
- **Write math expressions**: Perform calculations like `<origin xyz="0 ${arm_length / 2} 0" />`.
- **Define macros**: Create reusable chunks of URDF. You could create a `<xacro:leg ... />` macro and then call it twice for the right and left legs, passing in parameters like `prefix="right_"` and `prefix="left_"`.

Xacro files are not used directly by Gazebo or RViz. They are first converted into a final, plain URDF file by a Xacro parser. For the rest of this book, we will primarily be writing `.urdf.xacro` files.

## Adding Sensors to URDF

You can also attach sensors to your robot model within the URDF. This is done by adding a `<sensor>` tag within a `<gazebo>` block for a specific link. This tells the Gazebo simulator to enable a sensor plugin and attach it to that link.

Here is an example of adding a camera sensor to a "head" link:
```xml
<link name="head_link">
  ...
  <gazebo reference="head_link">
    <sensor name="head_camera" type="camera">
      <update_rate>30.0</update_rate>
      <camera>
        <horizontal_fov>1.396</horizontal_fov>
        <image>
          <width>800</width>
          <height>800</height>
          <format>R8G8B8</format>
        </image>
      </camera>
      <plugin name="camera_controller" filename="libgazebo_ros_camera.so">
        <ros>
          <namespace>/demo</namespace>
          <argument>--ros-args --remap /demo/image_raw:=/camera/image_raw</argument>
        </ros>
      </plugin>
    </sensor>
  </gazebo>
</link>
```
This XML block tells Gazebo to:
1. Attach a sensor to the `head_link`.
2. The sensor is of type `camera`.
3. The camera should publish images at 30 Hz.
4. The `libgazebo_ros_camera.so` plugin should be used. This plugin is what does the work of simulating the camera and publishing the images onto a ROS topic.
5. The images will be published on the `/camera/image_raw` topic.

---
## Exercise: Build a Simple Humanoid Torso

You will now create your first robot description file. You will model a very simple humanoid torso with two arms.

1.  **Create a Package**: Create a new ROS 2 package called `my_robot_description`.
2.  **Create a Xacro File**: Inside the package, create a directory called `urdf/` and inside that, a file named `torso.urdf.xacro`.
3.  **Define the Links**: In your Xacro file, define three links:
    -   `torso`: A simple box shape.
    -   `right_upper_arm`: A smaller, thinner box or cylinder.
    -   `left_upper_arm`: An identical arm link.
    Give them all some reasonable (non-zero) mass and inertia.
4.  **Define the Joints**:
    -   Create a **fixed** joint to connect a `base_link` (a simple, non-visible point of origin) to the `torso`. This grounds your robot.
    -   Create a **revolute** joint named `right_shoulder_joint` that connects the `torso` to the `right_upper_arm`. It should rotate around the Y-axis.
    -   Create another **revolute** joint named `left_shoulder_joint` for the left arm.
5.  **Visualize it**: Use the following ROS 2 command to parse your Xacro file and visualize the resulting URDF in **RViz**, the standard ROS 2 visualization tool.
    ```bash
    # First, make sure you have the 'joint_state_publisher_gui'
    # sudo apt-get install ros-humble-joint-state-publisher-gui

    # In one terminal, launch the visualization
    ros2 launch my_robot_description display.launch.py
    ```
    *(You will need to create the `display.launch.py` file, which is often boilerplate for visualizing URDFs. You can find many examples online to adapt.)*

    In the RViz window, you will see your robot model. Use the sliders in the `joint_state_publisher_gui` window to move the arm joints and see your robot move!
