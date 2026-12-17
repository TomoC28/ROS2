import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    pkg = get_package_share_directory('laser_processing')
    bringup = get_package_share_directory('course_robot_bringup')

    simulation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(bringup, 'launch', 'simulation.launch.py')),
        launch_arguments={'world': 'obstacles'}.items(),
    )

    laser = Node(
        package='laser_processing',
        executable='laser_processing',
        name='laser_processing',
        output='screen',
        parameters=[os.path.join(pkg, 'config', 'params.yaml')],
    )

    teleop = Node(
        package='teleop_twist_keyboard',
        executable='teleop_twist_keyboard',
        output='screen',
        prefix='xterm -e',                                   # teleop needs a real terminal
        remappings=[('cmd_vel', '/coursebot_cmd_vel')],      # bridge listens here
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', os.path.join(pkg, 'rviz', 'exercise3.rviz')],
        output='screen',
        parameters=[{'use_sim_time': True}],
    )

    return LaunchDescription([simulation, laser, teleop, rviz])