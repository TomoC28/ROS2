import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan


class LaserProcessing(Node):
    def __init__(self):
        super().__init__('laser_processing')
        self.declare_parameter('scan_topic', '') #iz yaml datoteke
        scan_topic = self.get_parameter('scan_topic').get_parameter_value().string_value

        self.create_subscription(
            LaserScan, scan_topic, self.scan_callback, qos_profile_sensor_data) #poruka, ime topica, callback za svaku poruku
        self.get_logger().info(f'Subscribed to "{scan_topic}"')

    def scan_callback(self, msg: LaserScan):
        valid = [r for r in msg.ranges
                 if math.isfinite(r) and msg.range_min <= r <= msg.range_max] #filtrira prazna mjerenja i mjerenja izvan dosega
        if valid:
            self.get_logger().info(
                f'Closest valid distance: {min(valid):.2f} m', throttle_duration_sec=0.5) #najblizi objekt
        else:
            self.get_logger().warn(
                'No valid samples in scan', throttle_duration_sec=2.0) #nema ispravnih mjerenja


def main(args=None):
    rclpy.init(args=args) #pocetak ros komunikacije
    node = LaserProcessing()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()