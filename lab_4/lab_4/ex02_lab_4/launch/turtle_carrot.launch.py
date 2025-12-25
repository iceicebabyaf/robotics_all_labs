from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('radius', default_value='2.0'),
        DeclareLaunchArgument('direction_of_rotation', default_value='1'),

        ExecuteProcess(cmd=['ros2', 'run', 'turtlesim', 'turtlesim_node'], output='screen'),

        Node(package='ex02', executable='turtle1_tf_broadcaster.py'),
        Node(package='ex02', executable='carrot_tf_broadcaster.py',
             parameters=[
                 {'radius': LaunchConfiguration('radius')},
                 {'direction_of_rotation': LaunchConfiguration('direction_of_rotation')}
             ]),
        Node(package='ex02', executable='turtle2_tf_listener.py'),

        ExecuteProcess(cmd=['xterm', '-e', 'ros2', 'run', 'turtlesim', 'turtle_teleop_key', '/turtle1'], output='screen'),

        Node(package='rviz2', executable='rviz2',
             arguments=['-d', '/home/icebaby/ros2_ws/src/ex02/config/carrot.rviz'])
    ])