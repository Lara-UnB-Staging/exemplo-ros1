"""Instala o módulo Python do pacote pelo catkin (catkin_python_setup)."""

from catkin_pkg.python_setup import generate_distutils_setup
from setuptools import setup

setup(**generate_distutils_setup(packages=["filtro_imu"], package_dir={"": "src"}))
