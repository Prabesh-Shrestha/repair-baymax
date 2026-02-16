import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class BaymaxTriageNode(Node):

    def __init__(self):

        super().__init__("baymax_triage_node")

        self.hr = None
        self.spo2 = None

        self.create_subscription(
            Float32,
            "/baymax/vitals/heart_rate_bpm_filtered",
            self.hr_cb,
            10
        )

        self.create_subscription(
            Float32,
            "/baymax/vitals/spo2_pct_filtered",
            self.spo2_cb,
            10
        )

        self.timer = self.create_timer(1.0, self.check)

        self.get_logger().info("Baymax ready to provide care.")

    def hr_cb(self, msg):

        self.hr = msg.data

    def spo2_cb(self, msg):

        self.spo2 = msg.data

    def check(self):

        if self.hr is None or self.spo2 is None:

            self.get_logger().info("Scanning patient vitals...")

            return

        if self.spo2 < 92:

            self.get_logger().error(
                f"EMERGENCY: SpO2={self.spo2:.1f}% HR={self.hr:.1f}"
            )

        elif self.hr > 110 or self.hr < 55:

            self.get_logger().warn(
                f"Attention required: SpO2={self.spo2:.1f}% HR={self.hr:.1f}"
            )

        else:

            self.get_logger().info(
                f"You are satisfied with your care. SpO2={self.spo2:.1f}% HR={self.hr:.1f}"
            )


def main():

    rclpy.init()

    node = BaymaxTriageNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()
