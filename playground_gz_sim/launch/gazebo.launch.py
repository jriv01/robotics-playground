import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument

from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PythonExpression

from launch_ros.actions import Node


def generate_launch_description():

    os.environ["LIBGL_ALWAYS_SOFTWARE"] = "1"

    package_name = "playground_gz_sim"

    # Launch Args
    world = LaunchConfiguration("world")
    world_arg = DeclareLaunchArgument(
        "world",
        default_value=os.path.join(
            get_package_share_directory(package_name=package_name),
            "worlds",
            "arena.world",
        ),
        description="World to load",
    )

    headless = LaunchConfiguration("headless")
    headless_arg = DeclareLaunchArgument(
        "headless",
        default_value="true",
        description="Whether to load Gazebo GUI",
    )

    rsp = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                os.path.join(
                    get_package_share_directory(package_name=package_name),
                    "rsp.launch.py",
                )
            ]
        ),
        launch_arguments={"use_sim_time": "true"}.items(),
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                os.path.join(
                    get_package_share_directory("ros_gz_sim"),
                    "launch",
                    "gz_sim.launch.py",
                )
            ]
        ),
        launch_arguments={
            "gz_args": [
                world,
                " -r -v4 ",
                PythonExpression(["'-s' if '", headless, "'== 'true' else ''"]),
            ],
            "on_exit_shutdown": "true",
        }.items(),
    )

    spawn_entity = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=["-topic", "robot_description", "-name", "playbot", "-z", "0.5"],
        output="screen",
    )

    # Launch the ROS-Gazebo bridge for normal topics
    bridge_params = os.path.join(
        get_package_share_directory(package_name=package_name), "gz_bridge.yaml"
    )
    ros_gz_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "--ros-args",
            "-p",
            f"config_file:={bridge_params}",
            "-p",
            f"use_sim_time:=true",
        ],
    )

    # Bridge images from webcam
    ros_image_bridge = Node(
        package="ros_gz_image",
        executable="image_bridge",
        arguments=[
            "/front_webcam/image_raw",
        ],
        output="screen",
    )
    return LaunchDescription(
        [
            # Args
            world_arg,
            headless_arg,
            # Nodes
            rsp,
            gazebo,
            spawn_entity,
            ros_gz_bridge,
            ros_image_bridge,
        ]
    )
