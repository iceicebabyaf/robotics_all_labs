import math
from geometry_msgs.msg import TransformStamped
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from turtlesim.msg import Pose


class CarrotTfBroadcaster(Node):
    def __init__(self):
        super().__init__('carrot_tf_broadcaster')
        self.declare_parameter('radius', 2.0)
        self.declare_parameter('direction_of_rotation', 1)
        self.radius = self.get_parameter('radius').value
        self.direction = self.get_parameter('direction_of_rotation').value
        self.angle = 0.0
        self.broadcaster = TransformBroadcaster(self)
        self.subscription = self.create_subscription(
            Pose, '/turtle1/pose', self.handle_pose, 1)
        self.timer = self.create_timer(0.1, self.publish_carrot)

    def handle_pose(self, msg):
        self.turtle1_x = msg.x
        self.turtle1_y = msg.y

    def publish_carrot(self):
        if not hasattr(self, 'turtle1_x'):
            return
        self.angle += 0.05 * self.direction
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'turtle1'
        t.child_frame_id = 'carrot1'
        t.transform.translation.x = self.radius * math.cos(self.angle)
        t.transform.translation.y = self.radius * math.sin(self.angle)
        t.transform.translation.z = 0.0
        t.transform.rotation.w = 1.0
        self.broadcaster.sendTransform(t)


def main():
    rclpy.init()
    node = CarrotTfBroadcaster()
    rclpy.spin(node)


if __name__ == '__main__':
    main()