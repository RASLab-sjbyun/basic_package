from setuptools import find_packages, setup

package_name = 'basic_package'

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
    maintainer='lab',
    maintainer_email='lab@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'basic_test_node = basic_package.basic_test_node:main',
            'sub_node = basic_package.sub_node:main',
            'pub_node = basic_package.pub_node:main',
            'pub_sub_node = basic_package.pub_sub_node:main'
        ],
    },
)
