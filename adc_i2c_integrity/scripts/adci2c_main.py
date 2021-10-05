#!/usr/bin/env python
import rospy
from adc_i2c_integrity import adc_signals

class adc_ros(object):
    def __init__(self):
        rospy.init_node('adc_node', anonymous=True)
        self.pub1 = rospy.Publisher('adc_topic', adc_signals, queue_size=1)

def construct_adc_msg(ros, sensor1, sensor2, sensor3):
    sensor_msg = [sensor1, sensor2, sensor3]
    ros.publish(sensor_msg)

def main(ros):
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        construct_adc_msg(ros, 1, 2, 3)
        rate.sleep()

if __name__ == '__main__':
    ros = adc_ros()
    main(ros)
    rospy.spin()
