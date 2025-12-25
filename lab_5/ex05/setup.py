from setuptools import find_packages, setup

package_name = 'ex0005'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/galaxy_movement.launch.py']),
        ('share/' + package_name, ['robot.gazebo.xacro']),
        ('share/' + package_name, ['robot.rviz']),           # твой конфиг

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='icebaby',
    maintainer_email='halfhpp@gmail.com',
    description='',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'galaxy_movement = ex05.galaxy_movement:main',   # ← важно: ex05.galaxy_movement
        ],
    },
)