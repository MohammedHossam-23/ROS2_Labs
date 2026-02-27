#!/usr/bin/env python3
import rclpy 
from rclpy.node import Node

class MyNode(Node):
    def __init__(self):
        super().__init__("My_First_Node")
        self.create_timer(2.0,self.timer_callback)
        self.counter = 0
    def timer_callback(self):
        self.get_logger().info(f"ROS2\ (^^) / YAYY HI Number : {self.counter} ")
        self.counter =self.counter +1

def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
    rclpy.shutdown
if __name__ =='__main__':
    main()