import rospy
import math
from std_msgs.msg import String
from gamepad_control.msg import motor_pwm
from std_msgs.msg import Float32MultiArray

class wifi_node(object):
    def __init__(self):
        rospy.init_node('wifi_node', anonymous=True)
        self.sub = rospy.Subscriber("wifi_topic", String, self.callbackstring)
        self.sub2 = rospy.Subscriber("adc_topic", Float32MultiArray, self.callbackadc)
        self.pub = rospy.Publisher("motor_request", motor_pwm, queue_size=10)
        self.string_data = String()
        self.joy_cords = {
            'x': 0.0,
            'y': 0.0
        }
        self.pwm_max = 20
        self.update = False
        self.sensors = [1.32, 2.64, 3.96, 4.5]
    def callbackstring(self, str_msg):
        self.string_data = str_msg.data
        split_xy = str_msg.data.split(';')
        if((self.joy_cords.get('x') != float(split_xy[0])) or (self.joy_cords.get('y') != float(split_xy[1]))):
            self.joy_cords['x'] = float(split_xy[0])
            self.joy_cords['y'] = float(split_xy[1])
            self.update = True
        if split_xy[2] != '':
            if self.pwm_max != int(split_xy[2]):
                self.pwm_max = int(split_xy[2])
                self.update = True
    def callbackadc(self, adc_msg):
        self.sensors[0] = adc_msg.data[0]
        self.sensors[1] = adc_msg.data[1]
        self.sensors[2] = adc_msg.data[2]
        self.sensors[3] = adc_msg.data[2]
        
def joy2pwm(x, y, wifi, max_duty):
    #Ustawienie limitu skalowania wypelnienia
    if max_duty > 100:
        max_duty = 100
        print("max_duty pwm is too high!")
    if max_duty < 10:
        max_duty = 10
        print("max_duty pwm is too low!")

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
    #    print("left= ", left)
    #    print("right =", right)
    # Przeskalowanie na wartosci PWM
    left = max_duty * left
    left = int(left)
    right = max_duty * right
    right = int(right)
    print("left= ", left)
    print("right =", right)
    # Konstrukcja wiadomosci motor_signal.msg
    motormsg = motor_pwm()
    motormsg.pwm_a = left
    motormsg.pwm_b = right
    print(max_duty)
    wifi.pub.publish(motormsg)
    return False


def main():
    wifi = wifi_node()
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        if(wifi.update):
            wifi.update = joy2pwm(wifi.joy_cords.get('x'),wifi.joy_cords.get('y'), wifi, wifi.pwm_max)
        rate.sleep()

if __name__ == '__main__':
    main()
    rospy.spin()
