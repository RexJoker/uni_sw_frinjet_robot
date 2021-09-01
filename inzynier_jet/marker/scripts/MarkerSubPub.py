#!/usr/bin/env python
import rospy
from nav_msgs.msg import Odometry
from visualization_msgs.msg import Marker

class MarkOdom(object):
    def __init__(self):
        self.sub = rospy.Subscriber('odom', Odometry, callbackOdometry)
        self.pub = rospy.Publisher('inzynier_jetrobot_viz', Marker, queue_size=10)
        self.OdomData = Odometry()
    def callbackOdometry(self, Odom_Msg):
        #Zapisywanie danych w istniejacej instacji klasy
        self.OdomData = Odom_Msg
        #Deklaracja Markeru dla rviz
        Marker.header.frame_id = '/map'
        Marker.header.stamp = rospy.get_time()
        Marker.ns = 'inz_jetrobot'
        Marker.action = Marker.ADD
        Marker.type = Marker.ARROW
        Marker.id = 0
        Marker.scale.x = 0.5
        Marker.scale.y = 0.1
        Marker.color.r = 1.0
        Marker.color.a = 1.0
        #Przeniesienie danych pozycji
        Marker.pose.position.x = data.pose.pose.position.x
        Marker.pose.position.y = data.pose.pose.position.y
        Marker.pose.position.z = data.pose.pose.position.z
        #Przeniesienie danych z orientacji
        Marker.pose.orientation.x = data.pose.pose.orientation.x
        Marker.pose.orientation.y = data.pose.pose.orientation.y
        Marker.pose.orientation.z = data.pose.pose.orientation.z
        Marker.pose.orientation.w = data.pose.pose.orientation.w

def main():
    rospy.init_node('inzynier_jetrobotViz', anonymous=True)
    marker_rviz = MarkOdom()
    #sub = rospy.Subscriber('odom', Odometry, callbackOdometry)
    #pub = rospy.Publisher('inzynier_jetrobot_viz', Marker, queue_size=10)
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        marker_rviz.pub.publish(Marker)
        rate.sleep()



if __name__ == '__main__':
    main()
    rospy.spin()
        
