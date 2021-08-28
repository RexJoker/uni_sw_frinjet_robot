#!/usr/bin/env python
import rospy
import Jetson.GPIO as GPIO
from std_msgs.msg import String, Int16
from controlcore.msg import motor_signals


class Motor_GPIO(object):
    def __init__(self):
        self.dir = {
            'A1': 16,
            'A2': 18,
            'B1': 22,
            'B2': 24,
            'OUT': [16, 18, 22, 24],
            'A1B1': [16, 22],
            'A2B2': [18, 24]
        }
        self.pwm_pins = {
            'A': 32,
            'B': 33,
            'AB': [32, 33]
        }
        self.duties = {
            'A': 10,
            'B': 10
        }
        GPIO.setmode(GPIO.BOARD)
        self.pwm_a = GPIO.PWM(self.pwm_pins.get("A"), 1000)
        self.pwm_b = GPIO.PWM(self.pwm_pins.get("B"), 1000)
        GPIO.setup(self.dir.get("OUT"), GPIO.OUT)
        GPIO.setup(self.pwm_pins.get("AB"), GPIO.OUT, initial=GPIO.HIGH)
        self.pwm_a.start(self.duties.get("A"))
        self.pwm_b.start(self.duties.get("B"))
    def stop_gpio(self):
        self.pwm_a.stop()
        self.pwm_b.stop()
        GPIO.cleanup()

class GPIOStation(object):
    def __init__(self):
        self.sub2 = rospy.Subscriber("motordrive_request", motor_signals, self.callbackmotor)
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
def motor_signal_update(req_pwm, req_dir, update, motor_gpio):
    #Zlistowanie mozliwych stanow wyjscia GPIO i konwersja do postaci 0/1
    list_gpiostate = {
        0: GPIO.LOW,
        1: GPIO.HIGH
    }
    #Ustawienie wyjsc GPIO zgodnie z zadanymi wartosciami
    GPIO.output(motor_gpio.dir.get("A1"), list_gpiostate.get(req_dir[0]))
    GPIO.output(motor_gpio.dir.get("A2"), list_gpiostate.get(req_dir[1]))
    GPIO.output(motor_gpio.dir.get("B1"), list_gpiostate.get(req_dir[2]))
    GPIO.output(motor_gpio.dir.get("B2"), list_gpiostate.get(req_dir[3]))
    #Ustawienie wypelnienia sygnalu pwm zgodnie z zadanymi procentowymi wartosciami
    motor_gpio.duties['A'] = req_pwm[0]
    motor_gpio.duties['B'] = req_pwm[1]
    motor_gpio.pwm_a.ChangeDutyCycle(motor_gpio.duties.get('A'))
    motor_gpio.pwm_a.ChangeDutyCycle(motor_gpio.duties.get('B'))
    return False

def main(gpiostation, motor_gpio):
    rospy.init_node('gpio_station', anonymous=True)
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        if gpiostation.update_motor:
            gpiostation.update_motor = motor_signal_update(gpiostation.motor_data.get('pwm'), gpiostation.motor_data.get('dir'), gpiostation.update_motor, motor_gpio)
            print("Wypelnienie sygnalu pwm_A = ", motor_gpio.duties.get('A'))
            print("Wypelnienie sygnalu pwm_B = ", motor_gpio.duties.get('B'))
        rate.sleep()


if __name__ == '__main__':
    gpiostation = GPIOStation()
    motor_gpio = Motor_GPIO()
    #Funkcja main
    main(gpiostation ,motor_gpio)
    #Zatrzymanie pwm i wyczyszczenie GPIO
    motor_gpio.stop_gpio()
    rospy.spin()
