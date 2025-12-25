from setuptools import setup
from glob import glob
import os

package_name = 'ex03'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    entry_points={
        'console_scripts': [
            'turtle_tf2_broadcaster = ex03.turtle_tf2_broadcaster:main',
            'turtle_tf2_listener = ex03.turtle_tf2_listener:main',
        ],
    },
)