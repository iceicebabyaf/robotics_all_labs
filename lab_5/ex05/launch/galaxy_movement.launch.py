from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue
import os

def generate_launch_description():
    pkg_share = FindPackageShare('ex05').find('ex05')

    robot_description_content = Command(['xacro ', os.path.join(pkg_share, 'robot.gazebo.xacro')])
    robot_description = {'robot_description': ParameterValue(robot_description_content, value_type=str)}

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[robot_description, {'use_sim_time': True, 'frame_prefix': 'spiral_bot/'}]
        ),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                PathJoinSubstitution([FindPackageShare('ros_gz_sim'), 'launch', 'gz_sim.launch.py'])
            ]),
            launch_arguments={'gz_args': '-r empty.sdf --render-engine ogre'}.items()
        ),

        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=['-name', 'spiral_bot', '-topic', 'robot_description', '-z', '0.5'],
            output='screen'
        ),

        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            arguments=[
                '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
                '/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist',
                '/model/spiral_bot/odometry@nav_msgs/msg/Odometry@gz.msgs.Odometry',
                '/model/spiral_bot/tf@tf2_msgs/msg/TFMessage@gz.msgs.Pose_V',
                '/joint_states@sensor_msgs/msg/JointState@gz.msgs.Model'
            ],
            remappings=[
                ('/model/spiral_bot/odometry', '/odom'),
                ('/model/spiral_bot/tf', '/tf')
            ],
            output='screen'
        ),

        Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
            arguments=['-d', os.path.join(pkg_share, 'robot.rviz')],
            parameters=[{'use_sim_time': True}]
        ),

        Node(
            package='ex01',
            executable='galaxy_movement',
            name='galaxy_movement',
            output='screen'
        )
    ])