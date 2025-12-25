from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import xacro
import os


def generate_launch_description():
    # Путь к xacro-файлу
    xacro_path = os.path.join(
        get_package_share_directory('ex02'),
        'urdf',
        'robot.urdf.xacro'
    )

    # Обработка xacro -> чистый URDF
    robot_description_config = xacro.process_file(xacro_path)
    robot_description = robot_description_config.toxml()

    return LaunchDescription([
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui'
        ),

        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description}]
        ),

        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen'
        )
    ])