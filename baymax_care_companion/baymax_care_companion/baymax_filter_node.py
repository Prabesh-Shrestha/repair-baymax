from collections import deque

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class BaymaxFilterNode(Node):

    def __init__(self):
        super().__init__("baymax_filter_node")

        self.declare_parameter("window_size", 10)

        self.hr_buf = deque(maxlen=self.get_parameter("window_size").value)
        self.spo2_buf = deque(maxlen=self.get_parameter("window_size").value)

        self.hr_pub = self.create_publisher(
            Float32,
            "/baymax/vitals/heart_rate_bpm_filtered",
            10
        )

        self.spo2_pub = self.create_publisher(
            Float32,
            "/baymax/vitals/spo2_pct_filtered",
            10
        )

        self.create_subscription(
            Float32,
            "/baymax/vitals/heart_rate_bpm",
            self.hr_cb,
            10
        )

        self.create_subscription(
            Float32,
            "/baymax/vitals/spo2_pct",
            self.spo2_cb,
            10
        )

        self.get_logger().info("Baymax filtering vitals...")

    def hr_cb(self, msg):

        self.hr_buf.append(msg.data)

        out = Float32()
        out.data = sum(self.hr_buf) / len(self.hr_buf)

        self.hr_pub.publish(out)

    def spo2_cb(self, msg):

        self.spo2_buf.append(msg.data)

        out = Float32()
        out.data = sum(self.spo2_buf) / len(self.spo2_buf)

        self.spo2_pub.publish(out)


def main():

    rclpy.init()

    node = BaymaxFilterNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()
