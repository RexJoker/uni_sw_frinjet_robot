#!/usr/bin/env python
import rospy
import math
from std_msgs.msg import String, Int32
from gamepad_control.msg import motor_pwm
from controlcore.msg import motor_signals

#Klasa dla Node zarzadzajacego danymi w strukturze ROS
class DataManagmentNode(object):
    def __init__(self):
        self.sub1 = rospy.Subscriber('key', Int32, self.callbackkey)
        self.sub2 = rospy.Subscriber('motor_request', motor_pwm, self.callbackmotpwm)
        self.pub1 = rospy.Publisher('motordrive_request', motor_signals, queue_size=1)
        self.I32Data = Int32()
        self.komenda = "None"
        self.update_mot = False
        self.md_req = [0, 0, 0, 0, 0, 0]
        # md_req = [PWMA, DIRA1, DIRA2, PWMB, DIRB1, DIRB2]

    def callbackkey(self, in_data):
        lista_komend = {
            120: "MoveStop",
            119: "MoveForward",
            97: "MoveLeft",
            100: "MoveRight",
            115: "MoveBackward",
        }
        self.komenda = lista_komend.get(in_data.data, "MoveStop")
        # if in_data.data == 120:
        #     self.komenda = "MoveStop"
        # if in_data.data == 119:
        #     self.komenda = "MoveForward"
        # if in_data.data == 97:
        #     self.komenda = "MoveLeft"
        # if in_data.data == 100:
        #     self.komenda = "MoveRight"
        # if in_data.data == 115:
        #     self.komenda = "MoveBackward"
        # rospy.loginfo("Command updated!")
        # rospy.loginfo(self.komenda)

    def callbackmotpwm(self, pwm_data):
        # pwm_a
        if pwm_data.pwm_a > 0:
            self.md_req[0] = math.fabs(pwm_data.pwm_a)
            self.md_req[1] = 1
            self.md_req[2] = 0
        if pwm_data.pwm_a == 0:
            self.md_req[0] = math.fabs(pwm_data.pwm_a)
            self.md_req[1] = 0
            self.md_req[2] = 0
        if pwm_data.pwm_a < 0:
            self.md_req[0] = math.fabs(pwm_data.pwm_a)
            self.md_req[1] = 0
            self.md_req[2] = 1
        # pwm_b
        if pwm_data.pwm_b > 0:
            self.md_req[3] = math.fabs(pwm_data.pwm_b)
            self.md_req[4] = 1
            self.md_req[5] = 0
        if pwm_data.pwm_b == 0:
            self.md_req[3] = math.fabs(pwm_data.pwm_b)
            self.md_req[4] = 0
            self.md_req[5] = 0
        if pwm_data.pwm_b < 0:
            self.md_req[3] = math.fabs(pwm_data.pwm_b)
            self.md_req[4] = 0
            self.md_req[5] = 1
        self.update_mot = True

#Funkcja do konstrukcji wiadomosci dla sterownika silnika
def cstr_msg(pwm_a, dir_a1, dir_a2, pwm_b, dir_b1, dir_b2):
    mot_s = motor_signals()
    mot_s.pwm = [pwm_a, pwm_b]
    mot_s.dir = [dir_a1, dir_a2, dir_b1, dir_b2]
    DataManagmentNode.pub1.publish(mot_s)
    return False
#Funkcja przetwarzania komend tekstowych na zadania do sterownika silnikow
def cmd_txt2motor(cmd):
    list_txt2motor = {
        "MoveStop": [0, 0, 0, 0, 0, 0],
        "MoveForward": [100, 1, 0, 100, 1, 0],
        "MoveLeft": [75, 1, 0, 88, 1, 0],
        "MoveRight": [88, 1, 0, 75, 1, 0],
        "MoveBackward": [100, 0, 1, 100, 0, 1],
    }
    mot_req = list_txt2motor.get(cmd, [0, 0, 0, 0, 0, 0])
    cstr_msg(mot_req[0], mot_req[1], mot_req[2], mot_req[3], mot_req[4], mot_req[5])
    return cmd

def main():
    rospy.init_node('DMN_Node', anonymous=True)
    dmn = DataManagmentNode()
    last_cmd = dmn.komenda
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        if dmn.komenda != last_cmd:
            last_cmd = cmd_txt2motor(dmn.komenda)
        if dmn.update_mot:
            dmn.update_mot = cstr_msg(dmn.md_req[0], dmn.md_req[1], dmn.md_req[2], dmn.md_req[3], dmn.md_req[4], dmn.md_req[5])
        rate.sleep()


if __name__ == '__main__':
    main()
    rospy.spin()
