# tilt_controller_node.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

class TiltControllerNode(Node):
    def __init__(self):
        super().__init__('tilt_controller_node')
        self.subscription = self.create_subscription(
            Float64,
            'imu_tilt',
            self.tilt_callback,
            10)
        self.get_logger().info('Tilt Controller Node started.')

    def tilt_callback(self, msg):
        tilt_angle = msg.data
        if tilt_angle > 5.0:
            self.get_logger().warn(f'WARNING: Tilt angle ({tilt_angle:.2f}) exceeded threshold. Sending correction command.')
        else:
            self.get_logger().info(f'INFO: Robot is stable. Tilt: {tilt_angle:.2f}')

def main(args=None):
    rclpy.init(args=args)
    node = TiltControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
