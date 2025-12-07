from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # Declare the launch argument
    tilt_increment_arg = DeclareLaunchArgument(
        'tilt_increment',
        default_value='0.02',
        description='Value to increment tilt by in each step.'
    )

    # Get the launch argument value
    tilt_increment_val = LaunchConfiguration('tilt_increment')

    return LaunchDescription([
        tilt_increment_arg,
        
        Node(
            package='chapter3_examples',
            executable='simulated_imu_node',
            name='simulated_imu_node',
            parameters=[{'tilt_increment': tilt_increment_val}]
        ),
        Node(
            package='chapter3_examples',
            executable='tilt_controller_node',
            name='tilt_controller_node'
        ),
    ])
