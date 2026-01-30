import rclpy as rp
from rclpy.node import Node

from turtlesim.msg import Pose


class Pose_Subscriber(Node):

    def __init__(self):
        super().__init__('PoseSubscription')
        self.subscription = self.create_subscription(Pose, '/turtle1/pose', self.callback, 10)

    def callback(self, msg):
        print("X :", msg.x, ", Y :", msg.y)


def main(args=None):
    rp.init(args=args)

    pose_sub = Pose_Subscriber()
    rp.spin(pose_sub)

    pose_sub.destroy_node()
    rp.shutdown()


if __name__ == '__main__':
    main()

