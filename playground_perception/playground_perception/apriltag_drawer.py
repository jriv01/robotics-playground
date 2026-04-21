import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from apriltag_msgs.msg import AprilTagDetectionArray
from cv_bridge import CvBridge
import cv2
import message_filters


class ApriltagDrawer(Node):
    def __init__(self):
        super().__init__("synced_tag_visualizer")
        self.bridge = CvBridge()

        self.image_sub = message_filters.Subscriber(
            self, Image, "/front_webcam/image_raw"
        )
        self.tag_sub = message_filters.Subscriber(
            self, AprilTagDetectionArray, "/detections"
        )

        # Synchronize topics within a 0.1 second window
        self.ts = message_filters.ApproximateTimeSynchronizer(
            [self.image_sub, self.tag_sub], queue_size=10, slop=0.1
        )
        self.ts.registerCallback(self.synchronized_callback)

        self.image_pub = self.create_publisher(
            Image, "/front_webcam/image_with_tags", 10
        )

    def synchronized_callback(self, image_msg, tag_msg):
        cv_image = self.bridge.imgmsg_to_cv2(image_msg, desired_encoding="bgr8")

        for detection in tag_msg.detections:
            # Draw lines
            pts = [(int(c.x), int(c.y)) for c in detection.corners]
            for i in range(4):
                cv2.line(cv_image, pts[i], pts[(i + 1) % 4], (0, 255, 0), 2)

            # Draw ID
            center_x = int(detection.centre.x)
            center_y = int(detection.centre.y)
            cv2.putText(
                cv_image,
                f"{detection.family}:{detection.id:02d}",
                (center_x, center_y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2,
            )

        # Publish the result
        out_msg = self.bridge.cv2_to_imgmsg(cv_image, encoding="bgr8")
        out_msg.header = image_msg.header
        self.image_pub.publish(out_msg)


def main(args=None):
    rclpy.init(args=args)

    node = ApriltagDrawer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info("Shutting down node...")
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
