import math
from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node
from tf2_ros import TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
from turtlesim.srv import Spawn

class FrameListener(Node):
    def __init__(self):
        super().__init__('turtle_tf2_frame_listener')
        self.delay = self.declare_parameter('delay', 5.0).value
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        self.spawner = self.create_client(Spawn, 'spawn')
        self.turtle_spawning_service_ready = False
        self.turtle_spawned = False
        self.publisher = self.create_publisher(Twist, 'turtle2/cmd_vel', 1)
        self.timer = self.create_timer(0.1, self.on_timer)  # каждые 0.1с

    def on_timer(self):
        from_frame_rel = 'turtle1'
        to_frame_rel = 'turtle2'

        if not self.turtle_spawning_service_ready:
            if self.spawner.service_is_ready():
                req = Spawn.Request()
                req.name = 'turtle2'
                req.x = 4.0
                req.y = 2.0
                req.theta = 0.0
                self.result = self.spawner.call_async(req)
                self.turtle_spawning_service_ready = True
            return

        if not self.turtle_spawned:
            if self.result.done():
                self.get_logger().info(f'Spawned {self.result.result().name}')
                self.turtle_spawned = True
            return

        try:
            when = self.get_clock().now() - rclpy.duration.Duration(seconds=self.delay)
            t = self.tf_buffer.lookup_transform_full(
                target_frame=to_frame_rel,
                target_time=rclpy.time.Time(),
                source_frame=from_frame_rel,
                source_time=when,
                fixed_frame='world',
                timeout=rclpy.duration.Duration(seconds=0.1))
        except TransformException:
            return

        msg = Twist()
        msg.angular.z = 4.0 * math.atan2(t.transform.translation.y, t.transform.translation.x)
        msg.linear.x = 2.0 * math.sqrt(t.transform.translation.x**2 + t.transform.translation.y**2)
        self.publisher.publish(msg)

def main():
    rclpy.init()
    node = FrameListener()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()