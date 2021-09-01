cmake_minimum_required(VERSION 3.0.2)
project(gamepad_control)

# add_compile_options(-std=c++11)

find_package(catkin REQUIRED COMPONENTS
  joy
  roscpp
  rospy
  sensor_msgs
  std_msgs
  message_generation
)

catkin_python_setup()

# Generate messages in the 'msg' folder
add_message_files(
  FILES
  motor_pwm.msg
)

## Generate added messages and services with any dependencies listed here
generate_messages(
  DEPENDENCIES
  sensor_msgs
  std_msgs
)

catkin_package(
 INCLUDE_DIRS include
 LIBRARIES gamepad_control
 CATKIN_DEPENDS message_runtime joy roscpp rospy sensor_msgs std_msgs
 DEPENDS system_lib
)

include_directories(
# include
  ${catkin_INCLUDE_DIRS}
)

catkin_install_python(PROGRAMS
  scripts/joystick_pwm.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
