## playground_perception

Package handling perception via camera, AprilTags, and other sensors

| Launch file       | Description                                                                    |
| ----------------- | ------------------------------------------------------------------------------ |
| apriltag.lauch.py | Launches apriltag detection using apriltag_ros, and publishes annotated images |

---

| Node            | Description                                                                   |
| --------------- | ----------------------------------------------------------------------------- |
| apriltag_drawer | Listens for detections and images, then draws those detections onto the image |
