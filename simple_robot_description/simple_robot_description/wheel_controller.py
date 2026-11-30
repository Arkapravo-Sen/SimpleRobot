import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class RobotMoveController(Node):
    def __init__(self):
        super().__init__('robot_move_controller')
        
        # Create a publisher for geometry_msgs/msg/Twist on the /cmd_vel topic
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Timer to run the control loop 10 times a second (0.1 seconds)
        self.timer = self.create_timer(0.1, self.control_loop)
        
        self.get_logger().info('Robot Move Controller Initialized. Starting movement sequence...')

    def control_loop(self):
        msg = Twist()
        
        # Example: Drive forward at 0.3 m/s and turn gently at 0.2 rad/s
        msg.linear.x = 0.3
        msg.angular.z = 0.2
        
        # Publish the velocity command
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = RobotMoveController()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()