import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'laser_processing'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']), #nalazi mape sa init py
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']), #kopira prazni file u ament index kako bi ros znao da paket postoji
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tomislav',
    maintainer_email='tomislav@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': ['laser_processing = laser_processing.laser_processing_node:main', #stvara executable laser processing
        ],
    },
)
