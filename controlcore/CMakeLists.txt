cmake_minimum_required(VERSION 2.8.3)
project(controlcore)

cmake_policy(SET CMP0054 OLD)

find_package(catkin REQUIRED COMPONENTS
  roscpp
  rospy
  std_msgs
  message_generation
)

find_library(JETSONGPIO_LIBRARY Jetson.GPIO /usr/lib/python2.7/dist-packages/Jetson)

catkin_python_setup()

# Generate messages in the 'msg' folder
add_message_files(
  FILES
  motor_signals.msg
)

## Generate added messages and services with any dependencies listed here
generate_messages(
  DEPENDENCIES
  std_msgs
)


catkin_package(
    CATKIN_DEPENDS
    roscpp
    rospy
    std_msgs
    message_runtime
)

include_directories(
  ${catkin_INCLUDE_DIRS}
  ${src}
  ${scripts}
)

catkin_install_python(PROGRAMS scripts/DataManagmentCore.py scripts/MotorDrive.py DESTINATION {CATKIN_PACKAGE_BIN_DESTINATION})
