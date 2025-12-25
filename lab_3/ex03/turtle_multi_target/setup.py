from setuptools import setup

package_name = 'turtle_multi_target'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/turtle_multi_target.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='you@example.com',
    description='Turtle multi target following demo',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'turtle_tf_broadcaster = turtle_multi_target.turtle_tf_broadcaster:main',
            'target_broadcaster = turtle_multi_target.target_broadcaster:main',  # ИСПРАВЛЕНО имя
            'turtle_controller = turtle_multi_target.turtle_controller:main',
        ],
    },
)