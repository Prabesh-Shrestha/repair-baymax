import random
import math
import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class BaymaxVitalsPub(Node):

    def __init__(self):
        super().__init__("baymax_vitals_pub")

        self.declare_parameter("hr_topic", "/baymax/vitals/heart_rate_bpm")
        self.declare_parameter("spo2_topic", "/baymax/vitals/spo2_pct")
        self.declare_parameter("rate_hz", 20.0)

        self.hr_topic = self.get_parameter("hr_topic").value
        self.spo2_topic = self.get_parameter("spo2_topic").value
        self.rate_hz = float(self.get_parameter("rate_hz").value)

        self.hr_pub = self.create_publisher(Float32, self.hr_topic, 10)
        self.spo2_pub = self.create_publisher(Float32, self.spo2_topic, 10)

        self.start_time = time.time()
        self.timer = self.create_timer(1.0 / self.rate_hz, self.tick)

        self.get_logger().info("Baymax vitals monitor active.")

    def tick(self):

        t = time.time() - self.start_time

        heart_rate = 78 + 5 * math.sin(t/6) + random.uniform(-3,3)
        spo2 = 97 + random.uniform(-0.5,0.5)

        if random.random() < 0.02:
            spo2 -= random.uniform(3,6)

        msg_hr = Float32()
        msg_hr.data = float(heart_rate)

        msg_spo2 = Float32()
        msg_spo2.data = float(spo2)

        self.hr_pub.publish(msg_hr)
        self.spo2_pub.publish(msg_spo2)


def main():
    rclpy.init()
    node = BaymaxVitalsPub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
