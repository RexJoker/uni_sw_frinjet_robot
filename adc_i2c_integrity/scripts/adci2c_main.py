#!/usr/bin/env python
import rospy
from adc_i2c_integrity import adc_signals
from std_msgs.msg import Int32
from smbus2 import SMBus

class adc_ros(object):
    def __init__(self):
        rospy.init_node('adc_node', anonymous=True)
        self.pub1 = rospy.Publisher('adc_topic', adc_signals, queue_size=1)

def construct_adc_msg(ros, sensor1, sensor2, sensor3):
    sensor_msg = [sensor1, sensor2, sensor3]
    ros.publish(sensor_msg)

def main(ros):
    adc_bus = SMBus(1)
    rate = rospy.Rate(10)
    adc_bus.write_byte_data(0x1D,0x24,0x80)
    sensors_tmp = [1.125, 2.125, 3.125]
    while not rospy.is_shutdown():
        sensor_data = [round(sensors_tmp[0],2), round(sensors_tmp[1],2), round(sensors_tmp[2],2)]
        construct_adc_msg(ros, sensor_data[0], sensor_data[1], sensor_data[2])
        print("TEMP_L:", adc_bus.read_byte_data(0x1D, 0x05))
        print("TEMP_H:", adc_bus.read_byte_data(0x1D, 0x06))
        rate.sleep()

if __name__ == '__main__':
    ros = adc_ros()
    main(ros)
    rospy.spin()
