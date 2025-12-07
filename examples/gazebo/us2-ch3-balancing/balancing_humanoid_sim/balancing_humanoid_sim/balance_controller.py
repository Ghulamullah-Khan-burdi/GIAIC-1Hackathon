# balance_controller.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from geometry_msgs.msg import WrenchStamped # or appropriate motor command message

class BalanceController(Node):
    def __init__(self):
        super().__init__('balance_controller')
        self.subscription = self.create_subscription(
            Imu,
            '/imu_sensor/imu', # Topic from Gazebo IMU plugin
            self.imu_callback,
            10
        )
        self.publisher_ = self.create_publisher(WrenchStamped, '/joint_commands', 10)
        self.get_logger().info('Balance Controller Node started.')

        self.kp = 0.5 # Proportional gain
        self.kd = 0.05 # Derivative gain (for future expansion)
        self.last_pitch_error = 0.0

    def imu_callback(self, msg):
        # Extract orientation (assuming quaternion is for a non-moving base for simplicity)
        # For a more realistic scenario, convert quaternion to Euler angles
        # and extract pitch for forward/backward tilt.
        # For simplicity in this example, we'll just use a direct value if available,
        # or simulate a pitch error based on roll/pitch from quaternion if needed.

        # Simplified: Assume a pitch measurement is directly available (not from quaternion math)
        # In a real IMU, you'd convert msg.orientation (Quaternion) to Euler angles (roll, pitch, yaw)
        # For this exercise, let's assume we can get a simplified pitch for illustration
        
        # This is a simplification. A real IMU message quaternion needs conversion.
        # For example, let's just make up an error based on a conceptual 'tilt'.
        # This part requires a real IMU message structure and quaternion math
        # For now, let's simulate a simple pitch from the quaternion data
        # For a proper conversion, use:
        # from tf_transformations import euler_from_quaternion
        # (roll, pitch, yaw) = euler_from_quaternion([msg.orientation.x, msg.orientation.y,
        #                                             msg.orientation.z, msg.orientation.w])
        # For the exercise, we'll make a placeholder for pitch error
        
        pitch_error = msg.orientation.y * 10.0 # Placeholder: Use y-component of quaternion as simplified pitch error

        self.get_logger().info(f'Received IMU data. Pitch error: {pitch_error:.2f}')

        # Proportional control
        command = self.kp * pitch_error
        
        # Create and publish command to joints
        wrench_msg = WrenchStamped()
        wrench_msg.header.stamp = self.get_clock().now().to_msg()
        wrench_msg.wrench.torque.y = command # Apply torque around Y-axis for pitch correction
        self.publisher_.publish(wrench_msg)
        self.get_logger().info(f'Published correction command: {command:.2f}')

def main(args=None):
    rclpy.init(args=args)
    controller = BalanceController()
    rclpy.spin(controller)
    controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
