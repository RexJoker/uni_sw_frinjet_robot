#!/usr/bin/env python
import serial
import rospy
import math
from gamepad_control.msg import motor_pwm

class bluetooth_ros(object):
    def __init__(self):
        rospy.init_node('bluetooth_node', anonymous=True)
        self.pub1 = rospy.Publisher('motor_request', motor_pwm, queue_size=1)

def joy2pwm(x, y, ros):
    # convert to polar
    r = math.hypot(x, y)
    t = math.atan2(y, x)

    # rotate by 45 degrees
    t += math.pi / 4

    # back to cartesian
    left = r * math.cos(t)
    right = r * math.sin(t)

    # rescale the new coords
    left = left * math.sqrt(2)
    right = right * math.sqrt(2)

    # clamp to -1/+1
    left = max(-1, min(left, 1))
    right = max(-1, min(right, 1))
    #    print("left= ", left)
    #    print("right =", right)
    # Przeskalowanie na wartosci PWM
    left = 100 * left
    left = int(left)
    right = 100 * right
    right = int(right)
    print("left= ", left)
    print("right =", right)
    # Konstrukcja wiadomosci motor_signal.msg
    motormsg = motor_pwm()
    motormsg.pwm_a = left
    motormsg.pwm_b = right
    ros.pub.publish(motormsg)

def string2msgs(blue_string):
    blue_split = float(blue_string.split(';'))
    joy2pwm(blue_split[0],blue_split[1])

def main(ros, blue):
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        response = blue.readline()
        blue_single_msg = response.split('\r\n')
        string2msgs(blue_single_msg)
        rate.sleep()


if __name__ == '__main__':
    ros = bluetooth_ros()
    blue = serial.Serial('/dev/ttyTHS1', timeout = 0.01)
    main(ros, blue)
    blue.close()
    rospy.spin()
