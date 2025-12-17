import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import time

class PickPlaceNode(Node):
    def __init__(self):
        super().__init__('pick_place_node')
        self.publisher_ = self.create_publisher(String, 'pick_place_status', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.step = 0

    def timer_callback(self):
        msg = String()
        if self.step == 0:
            msg.data = 'Moving to pick position'
        elif self.step == 1:
            msg.data = 'Picking object'
        elif self.step == 2:
            msg.data = 'Moving to place position'
        else:
            msg.data = 'Task completed'
        self.publisher_.publish(msg)
        self.get_logger().info(msg.data)
        self.step += 1
        if self.step > 3:
            self.destroy_timer(self.timer)

def main(args=None):
    rclpy.init(args=args)
    node = PickPlaceNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
