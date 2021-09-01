import rospy
from std_msgs.msg import String


def main():
    rospy.init_node('keyboard', anonymous=True)
    pub = rospy.Publisher('wifi_commands', String, queue_size=1)
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
         rate.sleep()
if __name__ == '__main__':
    main()
    rospy.spin()
