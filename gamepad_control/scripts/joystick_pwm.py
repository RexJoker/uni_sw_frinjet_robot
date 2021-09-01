#!/usr/bin/env python
import rospy
import math
from sensor_msgs.msg import Joy
from gamepad_control.msg import motor_pwm


class joysticks(object):
    def __init__(self):
        self.sub = rospy.Subscriber('joy', Joy, self.callbackjoy)
        self.pub = rospy.Publisher('motor_request', motor_pwm, queue_size=1)
        self.joy_data = Joy()
        self.joy_x = 0
        self.joy_y = 0
        self.update = False

    def callbackjoy(self, joy_msg):
        self.joy_data = joy_msg
        # print("x: ", joy_msg.axes[0])
        # print("y: ", joy_msg.axes[1])
        self.joy_x = (-1) * joy_msg.axes[0]
        self.joy_y = joy_msg.axes[1]
        self.update = True


def joy2pwm(x, y):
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
    jojo = joysticks()
    jojo.pub.publish(motormsg)
    return False


def main():
    rospy.init_node('joystick_motor', anonymous=True)
    jojo = joysticks()
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        if jojo.update:
            jojo.update = joy2pwm(jojo.joy_y, jojo.joy_x)
        rate.sleep()


if __name__ == '__main__':
    main()
    rospy.spin()
