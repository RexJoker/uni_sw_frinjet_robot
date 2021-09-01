#!/usr/bin/env python
import serial
import rospy
from gamepad_control.msg import motor_pwm

class bluetooth_ros(object):
    def __init__(self):
        rospy.init_node('bluetooth_node', anonymous=True)
        self.pub1 = rospy.Publisher('motor_request', motor_pwm, queue_size=1)

def main(ros, blue):
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        response = blue.readline()
        msg_command = response.split('\r\n')
        ros.pub1.publish(msg_command[0])
        print(msg_command[0])
        rate.sleep()


if __name__ == '__main__':
    ros = bluetooth_ros()
    blue = serial.Serial('/dev/ttyTHS1')
    main(ros, blue)
    blue.close()
    rospy.spin()
