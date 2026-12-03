cmake_minimum_required(VERSION 3.0.2)
project(filtro_imu)

find_package(catkin REQUIRED COMPONENTS rospy)

catkin_python_setup()
catkin_package()

catkin_install_python(PROGRAMS scripts/no_filtro.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION})

if(CATKIN_ENABLE_TESTING)
  catkin_add_nosetests(test/test_media_movel.py)
endif()
