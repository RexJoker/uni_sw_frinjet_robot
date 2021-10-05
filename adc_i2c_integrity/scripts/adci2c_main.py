#!/usr/bin/env python
import rospy
from std_msgs.msg import Int32

class adc_ros(object):
    def __init__(self):
        rospy.init_node('adc_node', anonymous=True)
        self.pub1 = rospy.Publisher('adc_topic', Int32, queue_size=1)

def main():
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        rate.sleep()


if __name__ == '__main__':
    ros = adc_ros()
    main()
    rospy.spin()
