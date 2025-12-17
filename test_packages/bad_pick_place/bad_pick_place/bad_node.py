import rclpy
from rclpy.node import Node

class BadNode(Node):
    def __init__(self):
        super().__init__('bad_node')
        self.get_logger().info("This node is broken")

def main():
    node = BadNode()
    while True:  p
        pass      
