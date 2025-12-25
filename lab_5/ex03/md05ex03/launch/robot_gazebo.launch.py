from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
import os

def generate_launch_description():
    pkg_name = 'md05ex03'
    pkg_share = FindPackageShare(pkg_name).find(pkg_name)

    model_file = os.path.join(pkg_share, 'robot.gazebo.xacro')

    # Генерируем robot_description из xacro
    robot_description_content = Command(['xacro ', model_file])
    robot_description = {'robot_description': robot_description_content}

    return LaunchDescription([
        # Robot State Publisher (публикует статические tf)
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[robot_description, {'use_sim_time': True}, {'frame_prefix': 'differential_robot/'}]
        ),

        # Запуск Gazebo
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                PathJoinSubstitution([
                    FindPackageShare('ros_gz_sim'),
                    'launch',
                    'gz_sim.launch.py'
                ])
            ]),
            launch_arguments={'gz_args': '-r empty.sdf --render-engine ogre'}.items()
        ),

        # Spawn робота (используем тот же robot_description с плагинами)
        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=[
                '-name', 'differential_robot',
                '-topic', 'robot_description',
                '-x', '0.0',
                '-y', '0.0',
                '-z', '0.5'
            ],
            output='screen'
        ),

        # Bridge для cmd_vel, clock, odom, tf, joint_states
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            arguments=[
                '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
                '/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist',

                '/model/differential_robot/odometry@nav_msgs/msg/Odometry@gz.msgs.Odometry',
                '/model/differential_robot/tf@tf2_msgs/msg/TFMessage@gz.msgs.Pose_V',
                '/joint_states@sensor_msgs/msg/JointState@gz.msgs.Model'
            ],
            remappings=[
                ('/model/differential_robot/odometry', '/odom'),
                ('/model/differential_robot/tf', '/tf')
            ],
            output='screen'
        ),

        # RViz
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
            arguments=['-d', os.path.join(pkg_share, 'robot.rviz')],
            parameters=[{'use_sim_time': True}]
        ),
    ])