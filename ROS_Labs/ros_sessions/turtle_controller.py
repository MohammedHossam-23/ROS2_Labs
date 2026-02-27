#!/usr/bin/env python3
import rclpy 
from rclpy.node import Node
from turtlesim.msg import Pose
from turtlesim.srv import SetPen
from geometry_msgs.msg import Twist
from functools import partial



class TurtleControl_Node(Node):
    def __init__(self):
        super().__init__("Turtle_Controlller")
        self.pervious_x_ = 0
        self.cmd_vel_pub_ = self.create_publisher(Twist,"/turtle1/cmd_vel",10,)
        self.pose_subscriber_ = self.create_subscription(
            Pose,
            "/turtle1/pose",
            self.pose_callback,
            10)
        self.get_logger().info("####### Turtle_Controlller has started #######")


    def pose_callback(self,pose:Pose):
        cmd = Twist()
        if pose.x > 9.0 or pose.x < 3.0 or pose.y > 9.0 or pose.y < 3.0  :
            cmd.linear.x = 1.0
            cmd.angular.z = 0.8
        else:
            cmd.linear.x = 5.0
            cmd._angular.z = 0.0
        self.cmd_vel_pub_.publish(cmd)

#        if pose.x > 5.5 and self.pervious_x_ < 5.5:
#             self.call_SetPen_service(220,0,0,5,0)
 #       elif pose.x < 5.5 and self.pervious_x_ > 5.5:
#            self.pervious_x_ = pose.x
 #           self.get_logger().info("Set pen color to Green")
 #           self.call_SetPen_service(0,220 ,0,5,0)
 
  #  def call_SetPen_service(self, r ,g , b ,width , off):
   #     SetPen_client = self.create_client(SetPen, "turtlesim/srv/SetPen")
    #    while not SetPen_client.wait_for_service(1.0):
     #       self.get_logger().warn("Waiting for service..... <(｀^´)>")    
#
 #       request = SetPen.Request    
  #      request.r = r
   #     request.b = b
    #    request.g = g
     #   request.width = width
      #  request.off = off

       # future = SetPen_client.call_async(request)    
        #future.add_done_callback(partial(self.callback_SetPen))
#    def callback_SetPen(self,future):
 #       try:  
  #          response = future.result()
   #     except Exception as e:
    #        self.get_logger().error("service call failled \(>_<)/ ya lahwaae %r "%(e,))    


def main(args=None):
    rclpy.init(args=args)
    node=TurtleControl_Node()
    rclpy.spin(node)
    rclpy.shutdown()
