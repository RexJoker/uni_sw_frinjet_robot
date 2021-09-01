cmake_minimum_required(VERSION 2.8.3)
project(marker)

cmake_policy(SET CMP0054 OLD)

find_package(catkin REQUIRED COMPONENTS
  roscpp
  rospy
  nav_msgs
  visualization_msgs
)
catkin_python_setup()
catkin_package(
    CATKIN_DEPENDS
    roscpp
    rospy
)

include_directories(
  ${catkin_INCLUDE_DIRS}
  ${src}
  ${scripts}
)
catkin_install_python(PROGRAMS scripts/MarkerSubPub.py DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION})
