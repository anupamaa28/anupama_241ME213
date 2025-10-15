#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from std_msgs.msg import String

class Publisher(Node):
    def __init__(self):
        super().__init__("introduction")
        self.publisher = self.create_publisher(String, 'greetings', 10)
        timer_period = 0.2
        self.timer = self.create_timer(timer_period, self.timer_callback)
    
    def timer_callback(self):
        msg = String()
        msg.data = "Hello, I am Anupama. Nice to meet you"
        self.publisher.publish(msg)
        self.get_logger().info(f"publishing '{msg.data}'")

def main(args=None):
    rclpy.init(args=args)

    introduction = Publisher()

    rclpy.spin(introduction)

    introduction.destroy_node()

    rclpy.shutdown()

    rclpy.shutdown()

if __name__=="__main__":
    main()