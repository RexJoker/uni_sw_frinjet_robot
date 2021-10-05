#!/usr/bin/env python
import rospy
import Jetson.GPIO as GPIO
from std_msgs.msg import String, Int16
from controlcore.msg import motor_signals


class Motor_GPIO(object):
    def __init__(self):
        self.DIR = {
            'A1': 16,
            'A2': 18,
            'B1': 22,
            'B2': 24,
            'OUT': [16, 18, 22, 24],
            'A1B1': [16, 22],
            'A2B2': [18, 24]
        }
        self.PWM = {
            'A': 32,
            'B': 33,
            'AB': [32, 33]
        }
        self.Duties = {
            'A': 10,
            'B': 10
        }

    def Init_GPIO(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.DIR.get("OUT"), GPIO.OUT)
        GPIO.setup(self.PWM.get("AB"), GPIO.OUT, initial=GPIO.HIGH)
    def Init_PWM(self):
        self.pwm_a = GPIO.PWM(self.PWM.get("A"), 1000)
        self.pwm_b = GPIO.PWM(self.PWM.get("B"), 1000)
        self.pwm_a.start(self.Duties.get("A"))
        self.pwm_b.start(self.Duties.get("B"))
    def Stop_GPIO(self):
        self.pwm_a.stop(self.Duties.get("A"))
        self.pwm_b.stop(self.Duties.get("B"))
        GPIO.cleanup()

class GPIOStation(object):
    def __init__(self):
        #self.sub1 = rospy.Subscriber('commands_topic', String, self.callbackstring)
        self.sub2 = rospy.Subscriber("motordrive_request", motor_signals, callbackmotor)
        
        self.string_data = String()
        self.motor_data = {
            'pwm': [0, 0],
            'dir': [0, 0, 0, 0]
        }
        self.update_motor = False

    def callbackmotor(self, motor_msg):
        self.motor_data['pwm'] = motor_msg.pwm
        self.motor_data['dir'] = motor_msg.dir
        self.update_motor = True

#Funkcja przetwarzajaca dane zadania sygnalow sterownika silnika przez DMN
def motor_signal_update(req_pwm, req_dir, update):
    #Zlistowanie mozliwych stanow wyjscia GPIO i konwersja do postaci 0/1
    list_gpiostate = {
        0: GPIO.LOW,
        1: GPIO.HIGH
    }
    #Ustawienie wyjsc GPIO zgodnie z zadanymi wartosciami
    GPIO.output(Motor_GPIO.DIR.get("A1"), list_gpiostate.get(req_dir[0]))
    GPIO.output(Motor_GPIO.DIR.get("A2"), list_gpiostate.get(req_dir[1]))
    GPIO.output(Motor_GPIO.DIR.get("B1"), list_gpiostate.get(req_dir[2]))
    GPIO.output(Motor_GPIO.DIR.get("B2"), list_gpiostate.get(req_dir[3]))
    #Ustawienie wypelnienia sygnalu PWM zgodnie z zadanymi procentowymi wartosciami
    Motor_GPIO.Duties['A'] = req_pwm[0]
    Motor_GPIO.Duties['B'] = req_pwm[1]
    Motor_GPIO.pwm_a.ChangeDutyCycle(Motor_GPIO.Duties.get['A'])
    Motor_GPIO.pwm_b.ChangeDutyCycle(Motor_GPIO.Duties.get['B'])
    return False

def main():
    rospy.init_node('gpio_station', anonymous=True)
    GPIOStation()
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        if GPIOStation.update_motor:
            GPIOStation.update_motor = motor_signal_update(GPIOStation.motor_data.get('pwm'), GPIOStation.motor_data.get('dir'), GPIOStation.update_motor)
            print("Wypelnienie sygnalu PWM_A = ", Motor_GPIO.Duties.get['A'])
            print("Wypelnienie sygnalu PWM_B = ", Motor_GPIO.Duties.get['B'])
        rate.sleep()


if __name__ == '__main__':
    #Inicjalizacja GPIO pod sterownik silnikow
    Motor_GPIO.Init_GPIO()
    Motor_GPIO.Init_PWM()
    #Funkcja main
    main()
    #Zatrzymanie PWM i wyczyszczenie GPIO
    Motor_GPIO.Stop_GPIO()
    rospy.spin()
