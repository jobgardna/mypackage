from setuptools import setup, find_packages

setup(
    name='mypackage',
    version='0.1',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='EDSA example python package',
    long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='https://github.com/<jobgardna>/<package-name>',
    author='<Job Gadiner>',
    author_email='<jobgardner@gmail.com>'
)