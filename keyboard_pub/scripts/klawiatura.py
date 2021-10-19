#!/usr/bin/env python
import readchar
import rospy
from std_msgs.msg import Int32


class Keyboard(object):
    def __init__(self):
        rospy.init_node('keyboard', anonymous=True)
        self.pub = rospy.Publisher('keyboard_topic', Int32, queue_size=1)
        self.int32_data = Int32()

def Informacja():
    print("---------Reczne sterowanie robotem InzynierJet--------------")
    print("------------------------------------------------------------")
    print("Sterowanie odbywa sie poprzez pojedyncze wcisniecia klawiszy")
    print("---Funkcje klawiszy: W - Ruch do przodu, S - Ruch do tylu---")
    print("---A - Ruch w Lewo, D - Ruch w prawo, X - Zatrzymaj robota--")
    print("------------------------------------------------------------")

def main():
    Informacja()
    kboard = Keyboard()
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
         key = readchar.readchar()
         print("Wcisnieto: ",[key, ord(key)])
         integer_key = ord(key)
         if key == '\x1b':
              rospy.signal_shutdown("Wylaczenie node'a klawiatury cyfrowej przez uzytkownika")
         kboard.pub.publish(integer_key)
         rate.sleep()
if __name__ == '__main__':
    main()
    rospy.spin()
 
