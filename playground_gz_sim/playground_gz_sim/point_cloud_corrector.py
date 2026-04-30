import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2


class PointCloudCorrector(Node):
    def __init__(self):
        super().__init__("synced_tag_visualizer")
        self.create_subscription(
            PointCloud2, "/front_rgbd_camera/points", self.callback, 10
        )
        self.pub = self.create_publisher(
            PointCloud2, "/front_rgbd_camera/points/corrected", 10
        )

    def callback(self, msg: PointCloud2):
        msg.header.frame_id = "front_rgbd_camera_link"
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = PointCloudCorrector()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("Shutting down node...")
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
