import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64

class WheelController(Node):
    def __init__(self):
        super().__init__('wheel_controller')
        self.left_pub = self.create_publisher(Float64, '/wheel_1/cmd_vel', 10)
        self.right_pub = self.create_publisher(Float64, '/wheel_2/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.get_logger().info('Individual Wheel Controller Initialized.')

    def timer_callback(self):
        msg_left = Float64()
        msg_right = Float64()
        msg_left.data = 1.0   # Speed for Wheel 1
        msg_right.data = -1.0 # Speed for Wheel 2
        
        self.left_pub.publish(msg_left)
        self.right_pub.publish(msg_right)

def main(args=None):
    rclpy.init(args=args)
    node = WheelController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
