import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():

    rtabmap_launch_dir = os.path.join(
        get_package_share_directory("rtabmap_launch"), "launch"
    )
    apriltag_launch_dir = os.path.join(
        get_package_share_directory("playground_perception")
    )

    apriltag_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(apriltag_launch_dir, "apriltag.launch.py")
        )
    )

    # TODO: Experiment and figure out wth these actually do
    rtab_args = [
        "--delete_db_on_start",
        "--RGBD/OptimizeMaxError",
        "0.0",  # Be super lenient
        "--RGBD/LocalRadius",
        "100.0",  # Look for landmarks globally, not just nearby
        "--Landmark/Variance",
        "0.001",  # Tell RTAB-Map the tags are VERY accurate
        "--Rtabmap/DetectionRate",
        "1",
        "--Odom/SensorDataConfig2D",
        "true",
        "--Grid/RayTracing",
        "true",  # Clears "ghost" walls when seen again
        "--Grid/3D",
        "false",  # Stick to 2D for the occupancy grid
        "--Grid/CellSize",
        "0.05",  # Standard 5cm resolution
    ]

    return LaunchDescription(
        [
            apriltag_launch,
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(rtabmap_launch_dir, "rtabmap.launch.py")
                ),
                launch_arguments={
                    # Gazebo
                    "use_sim_time": "true",
                    # Odom coming from gazebo
                    "visual_odometry": "false",
                    "icp_odometry": "false",
                    "odom_topic": "/odom",
                    # RGBD Camera
                    "rgb_topic": "/front_rgbd_camera/image_raw/image",
                    "depth_topic": "/front_rgbd_camera/image_raw/depth_image",
                    "camera_info_topic": "/front_rgbd_camera/image_raw/camera_info",
                    "approx_sync": "true",
                    "approx_sync_max_interval": "0.5",
                    "tag_topic": "/detections",
                    "rtabmap_viz": "true",
                    "frame_id": "base_link",
                    "args": " ".join(rtab_args),
                }.items(),
            ),
        ]
    )
