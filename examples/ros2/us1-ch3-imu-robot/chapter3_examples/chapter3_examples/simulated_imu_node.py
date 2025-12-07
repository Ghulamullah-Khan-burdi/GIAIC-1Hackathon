# simulated_imu_node.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

class SimulatedImuNode(Node):
    def __init__(self):
        super().__init__('simulated_imu_node')
        self.publisher_ = self.create_publisher(Float64, 'imu_tilt', 10)
        self.timer_ = self.create_timer(0.1, self.publish_tilt)
        self.tilt_ = 0.0
        self.get_logger().info('Simulated IMU Node started.')

    def publish_tilt(self):
        msg = Float64()
        msg.data = self.tilt_
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing tilt: {self.tilt_:.2f}')
        self.tilt_ += 0.01

def main(args=None):
    rclpy.init(args=args)
    node = SimulatedImuNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
