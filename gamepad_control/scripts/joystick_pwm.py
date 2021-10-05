#!/usr/bin/env python
import rospy
import math
from sensor_msgs.msg import Joy
from gamepad_control.msg import motor_pwm


class joysticks(object):
    def __init__(self):
        rospy.init_node('joystick_motor', anonymous=True)
        self.sub = rospy.Subscriber('joy', Joy, self.callbackjoy)
        self.pub = rospy.Publisher('motor_request', motor_pwm, queue_size=1)
        self.joy_data = Joy()
        self.joy_x = 0
        self.joy_y = 0
        self.max_duty = 40
        self.update = False
        self.button = [0, 0, 0, 0]
        #[ButtonA, ButtonB, ButtonX, ButtonY]
    def callbackjoy(self, joy_msg):
        self.joy_data = joy_msg
        # print("x: ", joy_msg.axes[0])
        # print("y: ", joy_msg.axes[1])
        self.joy_x = (-1) * joy_msg.axes[0]
        self.joy_y = joy_msg.axes[1]
        if self.button[0] < joy_msg.buttons[0]:
            self.max_duty -= 1
        if self.button[1] < joy_msg.buttons[1]:
            self.max_duty += 1
        if self.button[2] < joy_msg.buttons[3]:
            self.max_duty -= 5
        if self.button[3] < joy_msg.buttons[4]:
            self.max_duty += 5
        self.button = [joy_msg.buttons[0], joy_msg.buttons[1], joy_msg.buttons[3], joy_msg.buttons[4]]
        self.update = True


def joy2pwm(x, y, max_duty, jojo):
    if max_duty > 100:
        max_duty = 100
        print("max_duty too high!")
    if max_duty < 10:
        max_duty = 10
        print("max_duty too low!")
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
    left = max_duty * left
    left = int(left)
    right = max_duty * right
    right = int(right)
    print(max_duty)
    print("left= ", left)
    print("right =", right)
    # Konstrukcja wiadomosci motor_signal.msg
    motormsg = motor_pwm()
    motormsg.pwm_a = left
    motormsg.pwm_b = right
    jojo.pub.publish(motormsg)
    return False


def main():
    jojo = joysticks()
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        if jojo.update:
            jojo.update = joy2pwm(jojo.joy_y, jojo.joy_x, jojo.max_duty, jojo)
        rate.sleep()


if __name__ == '__main__':
    main()
    rospy.spin()
