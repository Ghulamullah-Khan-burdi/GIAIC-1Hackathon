---
sidebar_position: 5
---

# Chapter 5: Creating a Full Digital Twin

We've explored the components: a URDF to describe the robot, Gazebo to simulate its physics, and Unity to visualize it realistically. A true Digital Twin, however, is more than the sum of its parts. It's an integrated system where the virtual robot exists in a persistent, interactive world, mirroring the complexity of reality as closely as possible.

In this chapter, we'll discuss the final steps to elevate our models into a comprehensive digital twin.

## Visual vs. Physical Models

So far, we've used the same geometry for both the `<visual>` and `<collision>` tags in our URDF links. For a simple box, this is fine. But for a real humanoid, this is inefficient and inaccurate.

-   **Visual Model**: This should be a high-polygon, detailed 3D mesh that looks exactly like the real robot, complete with colors, textures, and small features. Its complexity makes it great for rendering but terrible for physics calculations.
-   **Physical (Collision) Model**: This should be a set of simple, primitive shapes (like spheres, cylinders, and boxes) that roughly approximates the shape of the robot's links. The physics engine can calculate collisions between these simple shapes thousands of times faster than it could with the detailed visual meshes.

A professional URDF for a humanoid robot will have a `<visual>` tag that points to a high-poly mesh file (e.g., `visual/torso.dae`) and a `<collision>` tag that points to a low-poly mesh or defines a simple primitive (e.g., `collision/torso.stl` or `<box size="..."/>`).

The `robot_state_publisher` and visualization tools like RViz will use the `<visual>` models. The physics engine in Gazebo will use the `<collision>` models. This gives you the best of both worlds: accurate physics and realistic visuals.

```xml
<link name="torso_link">
  <inertial>
    ...
  </inertial>
  <visual>
    <!-- High-poly mesh for looking good -->
    <origin xyz="0 0 0" rpy="0 0 0" />
    <geometry>
      <mesh filename="package://my_robot_description/meshes/visual/torso.dae"/>
    </geometry>
  </visual>
  <collision>
    <!-- Simple shape for fast physics -->
    <origin xyz="0 0 0.05" rpy="0 0 0" />
    <geometry>
      <box size="0.3 0.5 0.9"/>
    </geometry>
  </collision>
</link>
```

## Adding Environments

A robot doesn't exist in a vacuum. Its environment is just as important as the robot itself. Your digital twin should include a simulated world that is relevant to the tasks you want to test.

### Environments in Gazebo

In Gazebo, the environment is defined in a `.world` file. This is an SDF file that contains models for everything *except* your robot. This includes:
-   A ground plane.
-   Walls, doors, and other static structures.
-   Furniture like tables and chairs, which are themselves models with their own physics properties.
-   Light sources.

You can then include this world file in your Gazebo launch file. This allows you to test your robot's navigation and interaction skills in a consistent, repeatable environment.

### Environments in Unity

Unity's strength is creating rich, visually complex environments. You can use the Unity Editor to:
-   Build custom rooms and buildings.
-   Import thousands of high-quality assets from the Unity Asset Store (trees, furniture, vehicles, etc.).
-   Create dynamic lighting that simulates time of day.
-   Add other dynamic elements like people or vehicles.

This is particularly crucial for training perception systems. If you want your robot to learn to recognize a "cup," you need to train it on images of many different cups, in many different lighting conditions, on many different tables. Programmatically generating these varied environments in Unity is a powerful technique for creating the massive datasets needed for modern AI.

## The Complete Pipeline

A complete, end-to-end digital twin workflow looks like this:

1.  **Modeling**: Create the high-poly visual meshes in a 3D modeling tool like Blender. Create a simplified set of collision meshes.
2.  **URDF Authoring**: Write a `.urdf.xacro` file that brings the models together. Define the links with their visual and collision meshes, define their inertial properties, and connect them with joints. Add `<gazebo>` tags for sensors and plugins.
3.  **Physics Simulation (Gazebo)**: Create a launch file that starts Gazebo, loads a world, and spawns the robot from the URDF. Use this setup to develop and test low-level controllers, gait planning, and balancing.
4.  **High-Fidelity Simulation (Unity)**: Create a detailed Unity scene. Import the robot's visual models. Use the ROS-TCP-Connector to link the Unity simulation to your ROS 2 system. Use this setup to train and test perception algorithms (like object detection) and to create compelling visualizations of the robot's behavior.
5.  **Sim-to-Real Transfer**: Once the software works reliably in the digital twin, deploy it on the physical robot. This step always involves careful calibration and testing, as the real world will inevitably behave slightly differently than the simulation.

---
## Exercise: Create a Room and Interact with Objects

This final exercise for the module will have you create a simple, interactive scene.

1.  **Create a Gazebo World**:
    -   Create a new `.world` file for Gazebo.
    -   In this file, add a `ground_plane`.
    -   Add a simple `box` model to act as a table.
    -   Add a `sphere` or `cylinder` model to act as an object sitting on the table.
    -   You can find many examples of basic world files in the official Gazebo documentation.
2.  **Update your Launch File**:
    -   Modify the Gazebo launch file from the previous chapter's exercise to load your new world file.
    -   The `gazebo.launch.py` file from `gazebo_ros` can take a `world` argument. You'll need to pass the path to your new world file.
3.  **Spawn your Robot**:
    -   Use the same launch file to spawn the legged robot you created in the last exercise. Position it so that it spawns near the table.
4.  **The "Interaction"**:
    -   The goal is to have your robot "interact" with the object on the table. For now, this interaction will be very simple: try to knock it over!
    -   Write a simple ROS 2 node that sends joint commands to one of your robot's arms, making it swing forward.
    -   Run your launch file, wait for the robot to balance, and then run your new arm-swinging node.
5.  **Verify**:
    -   In the Gazebo window, you should see your robot standing in the room you created.
    -   When you run your new node, the robot's arm should swing and push the object off the table.

This simple exercise demonstrates the full power of a digital twin: a robot with its own controllers existing in a persistent world with other objects, all interacting through the simulation's physics engine. You have successfully created a complete, albeit simple, digital twin.
