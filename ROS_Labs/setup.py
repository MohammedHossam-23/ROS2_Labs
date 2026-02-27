from setuptools import find_packages, setup

package_name = 'ros_sessions'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mohammed',
    maintainer_email='mohammed@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "test_node = ros_sessions.my_first_node:main",
            "draw_circle = ros_sessions.draw_circle:main",
            "pose_subscriber = ros_sessions.pose_sub:main",
            "Turtle_Controller = ros_sessions.turtle_controller:main"
        ],
    },
)
