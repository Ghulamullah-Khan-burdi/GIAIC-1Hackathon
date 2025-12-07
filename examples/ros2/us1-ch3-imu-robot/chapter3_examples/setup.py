import os
from glob import glob
from setuptools import setup

package_name = 'chapter3_examples'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='student',
    maintainer_email='student@example.com',
    description='IMU simulation examples for Chapter 3',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'simulated_imu_node = chapter3_examples.simulated_imu_node:main',
            'tilt_controller_node = chapter3_examples.tilt_controller_node:main',
        ],
    },
)
