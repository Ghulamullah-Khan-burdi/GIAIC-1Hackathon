import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    pkg_balancing_humanoid_sim = get_package_share_directory('balancing_humanoid_sim')
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')

    # Path to the world file
    world_file_name = 'simple_room.world'
    world_path = os.path.join(pkg_balancing_humanoid_sim, 'world', world_file_name)

    # Launch argument for use_sim_time
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')

    # Gazebo launch
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gazebo.launch.py')
        ),
        launch_arguments={'world': world_path}.items()
    )

    # Robot State Publisher node
    robot_description_path = os.path.join(pkg_balancing_humanoid_sim, 'urdf', 'legged_humanoid.urdf.xacro')
    
    # Process the xacro file
    from xacro import process_file
    doc = process_file(robot_description_path)
    robot_description_content = doc.toprettyxml(indent='  ')


    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description_content, 'use_sim_time': use_sim_time}],
        arguments=[robot_description_path]
    )

    # Spawn entity node
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', 'legged_humanoid', '-topic', 'robot_description', '-x', '0', '-y', '0', '-z', '1.0'],
        output='screen'
    )

    # Balance Controller node
    balance_controller_node = Node(
        package='balancing_humanoid_sim',
        executable='balance_controller',
        name='balance_controller',
        output='screen'
    )


    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation (Gazebo) clock if true'),
        gazebo,
        robot_state_publisher_node,
        spawn_entity,
        balance_controller_node
    ])
