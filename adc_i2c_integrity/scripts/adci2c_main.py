#!/usr/bin/env python
import rospy
from std_msgs.msg import Int32
from smbus2 import SMBus

class adc_ros(object):
    def __init__(self):
        rospy.init_node('adc_node', anonymous=True)
        self.pub1 = rospy.Publisher('adc_topic', Int32, queue_size=1)

def main():
    adc_bus = SMBus(1)
    rate = rospy.Rate(10)
    adc_bus.write_byte_data(0x1D,0x24,0x80)
    while not rospy.is_shutdown():
        print("TEMP_L:", adc_bus.read_byte_data(0x1D, 0x05))
        print("TEMP_H:", adc_bus.read_byte_data(0x1D, 0x06))
        rate.sleep()


if __name__ == '__main__':
    ros = adc_ros()
    main()
    rospy.spin()
