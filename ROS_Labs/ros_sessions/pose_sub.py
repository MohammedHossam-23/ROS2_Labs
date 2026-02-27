#!/usr/bin/env python3
import rclpy 
from rclpy.node import Node
from turtlesim.msg import Pose

class PoseSubscriber_Node(Node):
    def __init__(self):
        super().__init__("Pose_subscirber")
        self.pose_subscriber_ = self.create_subscription(
            Pose,
            "/turtle1/pose",
            self.pose_callback,
            10)
        
    def pose_callback(self,msg:Pose):
        self.get_logger().info("( " + str(msg.x)+", "+str(msg.y)+", "+str(msg._theta)+")"   )        





def main(args=None):
    rclpy.init(args=args)
    node = PoseSubscriber_Node()
    rclpy.spin(node)
    rclpy.shutdown()

#if __name__ =='__main__':
#    main()