import math
from geometry_msgs.msg import Twist, TransformStamped
from turtlesim.msg import Pose
from turtlesim.srv import Spawn
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster, TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener


class Turtle2TfListener(Node):
    def __init__(self):
        super().__init__('turtle2_tf_listener')

        # --- Спавним turtle2 ---
        self.spawn_client = self.create_client(Spawn, '/spawn')
        while not self.spawn_client.wait_for_service(timeout_sec=1.0):
            pass
        req = Spawn.Request()
        req.x = 5.0
        req.y = 5.0
        req.theta = 0.0
        req.name = 'turtle2'
        self.spawn_client.call_async(req)

        # --- TF ---
        self.broadcaster = TransformBroadcaster(self)
        self.buffer = Buffer()
        self.listener = TransformListener(self.buffer, self)

        # --- Cmd ---
        self.publisher = self.create_publisher(Twist, '/turtle2/cmd_vel', 1)

        # --- Pose ---
        self.subscription = self.create_subscription(
            Pose, '/turtle2/pose', self.handle_pose, 1)

        # --- Timer ---
        self.timer = self.create_timer(0.1, self.follow_carrot)

    def handle_pose(self, msg):
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'
        t.child_frame_id = 'turtle2'
        t.transform.translation.x = msg.x
        t.transform.translation.y = msg.y
        t.transform.translation.z = 0.0
        q = self.quat_from_yaw(msg.theta)
        t.transform.rotation.x = q[0]
        t.transform.rotation.y = q[1]
        t.transform.rotation.z = q[2]
        t.transform.rotation.w = q[3]
        self.broadcaster.sendTransform(t)

    def quat_from_yaw(self, yaw):
        cy = math.cos(yaw * 0.5)
        sy = math.sin(yaw * 0.5)
        return [0.0, 0.0, sy, cy]

    def follow_carrot(self):
        try:
            t = self.buffer.lookup_transform('turtle2', 'carrot1', rclpy.time.Time())
        except TransformException:
            return

        msg = Twist()
        # --- Линейная скорость ---
        distance = math.hypot(t.transform.translation.x, t.transform.translation.y)
        msg.linear.x = 1.5 * distance  # Умеренная скорость

        # --- Угловая скорость ---
        angle_to_carrot = math.atan2(t.transform.translation.y, t.transform.translation.x)
        msg.angular.z = 3.0 * angle_to_carrot  # Быстро поворачивается

        self.publisher.publish(msg)


def main():
    rclpy.init()
    node = Turtle2TfListener()
    rclpy.spin(node)


if __name__ == '__main__':
    main()