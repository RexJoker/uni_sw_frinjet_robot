#!/usr/bin/env python
import serial
import rospy
import math
from gamepad_control.msg import motor_pwm
from std_msgs.msg import Float32MultiArray

class bluetooth_ros(object):
    def __init__(self):
        rospy.init_node('bluetooth_node', anonymous=True)
        self.pub1 = rospy.Publisher('motor_request', motor_pwm, queue_size=1)
        self.sub1 = rospy.Subscriber("adc_topic", Float32MultiArray , self.callbackadc)
        self.sensors = [1.32 ,2.64 ,3.96, 4.5]
    def callbackadc(self, adc_msg):
        self.sensors[0] = adc_msg.data[0]
        self.sensors[1] = adc_msg.data[1]
        self.sensors[2] = adc_msg.data[2]
        self.sensors[3] = adc_msg.data[2]
        

def joy2pwm(y, x, max_duty, ros):
    #Limit skalowania wypelnienia pwm
    if max_duty > 100:
        max_duty = 100
        print("max_duty too high!")
    if max_duty < 10:
        max_duty = 10
        print("max_duty too low!")

    x = -1 * x
    y = -1 * y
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
    # Przeskalowanie na wartosci PWM
    left = int(max_duty) * left
    left = int(left)
    right = int(max_duty) * right
    right = int(right)
    print("left= ", left)
    print("right =", right)
    # Konstrukcja wiadomosci motor_signal.msg
    motormsg = motor_pwm()
    motormsg.pwm_a = left
    motormsg.pwm_b = right
    print(max_duty)
    ros.pub1.publish(motormsg)
#Wstepna konwersja struktury przesylanych danych przez bluetooth
def string2msgs(blue_string, ros):
    blue_split = blue_string.split(';')
    joy2pwm(float(blue_split[0]),float(blue_split[1]),float(blue_split[2]), ros)
#Konwersja danych liczbowych z czujnikow na pakiet danych do bluetooth
def sensors2string(sensor1, sensor2, sensor3):
    return str(round(sensor1, 2)) + ';' + str(round(sensor2, 2)) + ';' + str(round(sensor3, 2)) + '\r\n'

def main(ros, blue):
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        response = blue.readline()
        blue_single_msg = response.split('\r\n')
        if (blue_single_msg[0].find(';') != -1):
            string2msgs(blue_single_msg[0], ros)
        blue.write(sensors2string(ros.sensor[0], ros.sensor[1], ros.sensor[2]))
        rate.sleep()

if __name__ == '__main__':
    ros = bluetooth_ros()
    blue = serial.Serial('/dev/ttyTHS1', timeout = 0.01)
    main(ros, blue)
    blue.close()
    rospy.spin()
