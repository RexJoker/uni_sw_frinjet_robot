#!/usr/bin/env python
import serial
import rospy
from std_msgs.msg import String

class bluetooth_ros(object):
    def __init__(self):
         self.pub1 = rospy.Publisher('bluetooth_commands', String, queue_size=1)
         self.StringData = String()

def main():
    rospy.init_node('bluetooth_node', anonymous=True)
    blue_ros = bluetooth_ros()
    blue = serial.Serial('/dev/ttyTHS1')
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
         blue.write('hello\n')
         response = blue.readline()
         msg_command = response.split('\r\n')
         blue_ros.pub1.publish(msg_command[0])
         print(msg_command[0])
         rate.sleep()


if __name__ == '__main__':
    main()
    blue.close()
    rospy.spin()
