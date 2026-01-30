import rclpy as rp
from rclpy.node import Node

from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

class PubSub(Node):

	def __init__(self):
		super().__init__('pubsub')
		self.subscription = self.create_subscription(Pose, '/turtle1/pose', self.callback, 10)
		self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
		self.timer = self.create_timer(0.5, self.timer_callback)
		self.pose_data = Pose()
		self.cmd_vel_data = Twist()
    
	def callback(self, msg):
		self.pose_data  = msg   

	def timer_callback(self):
		if (self.pose_data.x >= 6):
			self.cmd_vel_data.linear.x =  - 1.0
		elif (self.pose_data.x <= 4):
			self.cmd_vel_data.linear.x =   1.0
		else: 
			self.cmd_vel_data.linear.x =   0.0
			
		self.publisher.publish(self.cmd_vel_data)

def main(args=None):
	rp.init(args=args)

	pub_sub = PubSub()
	rp.spin(pub_sub)

	pub_sub.destroy_node()
	rp.shutdown()

if __name__ == '__main__':
	main()
