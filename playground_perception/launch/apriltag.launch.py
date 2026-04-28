import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    apriltag_config = os.path.join(
        get_package_share_directory("playground_perception"), "config", "apriltag.yaml"
    )

    # 1. AprilTag Detector Node
    tag_node = Node(
        package="apriltag_ros",
        executable="apriltag_node",
        name="apriltag_detector",
        parameters=[apriltag_config],
        remappings=[
            ("image_rect", "/front_rgbd_camera/image_raw/image"),
            ("camera_info", "/front_rgbd_camera/image_raw/camera_info"),
            ("detections", "/tag_detections"),  # This matches rtabmap's tag_topic arg
        ],
    )

    drawer_node = Node(
        package="playground_perception",
        executable="apriltag_drawer",
        remappings=[
            ("front_webcam/image_raw", "/front_rgbd_camera/image_raw/image"),
            (
                "front_webcam/image_with_tags",
                "/front_rgbd_camera/image_raw/image_with_tags",
            ),
            ("detections", "/tag_detections"),  # This matches rtabmap's tag_topic arg
        ],
    )

    return LaunchDescription(
        [
            tag_node,
            drawer_node,
        ]
    )
