#!/usr/bin/env python3
import board
import busio
import rospy
from std_msgs.msg import Float32MultiArray, MultiArrayDimension
import adafruit_ads1x15.ads1015 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

class adc_ros(object):
    def __init__(self):
        rospy.init_node('adc_node', anonymous=True)
        self.pub1 = rospy.Publisher('adc_topic', Float32MultiArray, queue_size=1)

def construct_adc_msg(ros, sensor1, sensor2, sensor3, sensor4):
    #Definicja msg
    msg = Float32MultiArray()
    #Zdefiniowanie parametru wiadomosci Float32MultiArray: layout, czyli wiadomosc 1 kolumnowa, bez offsetu, 4 dane
    msg.layout.data_offset = 0 
    msg.layout.dim = [MultiArrayDimension()]
    msg.layout.dim[0].label = "AnInputs"
    msg.layout.dim[0].size = 1
    msg.layout.dim[0].stride = 4
    #Zlozenie danych pomiarowych do jednej tabeli
    msg_data = [sensor1, sensor2, sensor3, sensor4]
    msg.data = msg_data

    ros.publish(msg)

def main(ros):
    #Deklaracja i inicjalizacja komunikacji i2c miedzy jetson a ads_module
    busio_i2c = busio.I2C(board.SCL, board.SDA)
    adc_module = ADS.ADS1015(busio_i2c)
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        #Deklaracja i pobieranie danych z poszczegolnych pomiarow adc
        AIn0 = AnalogIn(adc_module, ADS.P0)
        AIn1 = AnalogIn(adc_module, ADS.P1)
        AIn2 = AnalogIn(adc_module, ADS.P2)
        AIn3 = AnalogIn(adc_module, ADS.P3)
        #zaokraglenie do %.2f napiec z pomiarow adc
        volt_ain0 = round(AIn0.voltage, 2)
        volt_ain1 = round(AIn1.voltage, 2)
        volt_ain2 = round(AIn2.voltage, 2)
        volt_ain3 = round(AIn3.voltage, 2)
        #konstrukcja msgs do ros
        construct_adc_msg(ros, volt_ain0, volt_ain1, volt_ain2, volt_ain3)
        rate.sleep()

if __name__ == '__main__':
    ros = adc_ros()
    main(ros)
    rospy.spin()
