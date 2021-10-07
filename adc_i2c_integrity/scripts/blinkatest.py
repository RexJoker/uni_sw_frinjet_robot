#!/usr/bin/env python3
import board
import busio
import rospy
from std_msgs.msg import Float32MultiArray
import adafruit_ads1x15.ads1015 as ADS
from adafruit_ads1x15.analog_in import AnalogIn

class adc_ros(object):
    def __init__(self):
        rospy.init_node('adc_node', anonymous=True)
        self.pub1 = rospy.Publisher('adc_topic', Float32MultiArray, queue_size=1)

def main(ros):
    #Try to create an I2C dev
    i2c = busio.I2C(board.SCL, board.SDA)
    ads = ADS.ADS1015(i2c)

    rate = rospy.Rate(10)
    while not rospy.is_shutdown():

        chan0 = AnalogIn(ads, ADS.P0)
        chan1 = AnalogIn(ads, ADS.P1)
        chan2 = AnalogIn(ads, ADS.P2)
        chan3 = AnalogIn(ads, ADS.P3)

        volt_chan0 = round(chan0.voltage,2)
        volt_chan1 = round(chan1.voltage,2)
        volt_chan2 = round(chan2.voltage,2)
        volt_chan3 = round(chan3.voltage,2)
        volt_msg = [volt_chan0, volt_chan1, volt_chan2, volt_chan3]
        ros.pub1.publish(data = volt_msg)
        rate.sleep()

if __name__ == '__main__':
    ros = adc_ros()
    main(ros)
    rospy.spin()
