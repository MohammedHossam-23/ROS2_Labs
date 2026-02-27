#!/usr/bin/env python3
import rclpy 
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DrawCircle_Node(Node):
    def __init__(self):
        super().__init__("Draw_Circle")
        self.cmd_vel_pub_ = self.create_publisher(Twist,"/turtle1/cmd_vel",10)
        self.timer = self.create_timer(0.5,self.send_velocity_command)
        self.get_logger().info("##____Draw_Circle_Started____##")

    def send_velocity_command(self):
        msg = Twist()
        msg.linear.x = 3.0
        msg.angular.z = 1.0
        self.cmd_vel_pub_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DrawCircle_Node()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ =='__main__':
    main()