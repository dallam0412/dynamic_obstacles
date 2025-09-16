import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Wrench
import math
import time

class Oscillator(Node):
    def __init__(self):
        super().__init__('box_oscillator')
        topic = self.declare_parameter("topic", "/box/gazebo_ros_force").value
        self.publisher = self.create_publisher(Wrench, topic, 10)
        
        self.start_time = time.time()
        self.timer = self.create_timer(0.05, self.timer_callback)  # 20 Hz

    def timer_callback(self):
        msg = Wrench()
        period = 2.0
        half = period / 2.0
        t = time.time() - self.start_time
        phase = (t % period)
        msg.force.x = 0.0   # oscillates back and forth
        if phase < half:
        	msg.force.y = 6.0
        else:
        	msg.force.y = -6.0
        msg.force.z = 0.0
        msg.torque.x = 0.0
        msg.torque.y = 0.0
        msg.torque.z = 0.0
        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = Oscillator()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

