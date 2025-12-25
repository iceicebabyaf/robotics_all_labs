import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class GalaxyMover(Node):
    def __init__(self):
        super().__init__('galaxy_movement')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)

        # Параметры спирали
        self.linear_speed = 0.3       # постоянная линейная скорость
        self.max_angular = 1.5        # максимальная угловая скорость (в центре)
        self.min_angular = 0.2        # минимальная (на максимальном радиусе)
        self.angular_speed = self.max_angular
        self.angular_step = 0.01      # шаг изменения угловой скорости
        self.expanding = True         # направление: расширение или сжатие

        self.timer = self.create_timer(0.1, self.timer_callback)
        self.get_logger().info('spiral_bot started drawing galaxy spiral!')

    def timer_callback(self):
        twist = Twist()
        twist.linear.x = self.linear_speed

        if self.expanding:
            twist.angular.z = self.angular_speed
            self.angular_speed -= self.angular_step
            if self.angular_speed <= self.min_angular:
                self.expanding = False
        else:
            twist.angular.z = self.angular_speed
            self.angular_speed += self.angular_step
            if self.angular_speed >= self.max_angular:
                self.expanding = True

        self.pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = GalaxyMover()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()