from setuptools import find_packages, setup

package_name = 'compteur_bidi'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Etudiant',
    maintainer_email='etudiant@email.com',
    description='Mini projet ROS 2 — Compteur bidirectionnel',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'noeud_a = compteur_bidi.noeud_a:main',
            'noeud_b = compteur_bidi.noeud_b:main',
        ],
    },
)
