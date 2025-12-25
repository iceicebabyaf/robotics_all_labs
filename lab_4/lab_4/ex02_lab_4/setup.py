from setuptools import setup
from glob import glob

package_name = 'ex02'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.py')),
        ('share/' + package_name + '/config', glob('config/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    entry_points={
        'console_scripts': [
            'turtle1_tf_broadcaster.py = ex02.turtle1_tf_broadcaster:main',
            'carrot_tf_broadcaster.py = ex02.carrot_tf_broadcaster:main',
            'turtle2_tf_listener.py = ex02.turtle2_tf_listener:main',
        ],
    },
)