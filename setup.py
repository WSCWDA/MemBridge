from setuptools import find_packages, setup

setup(
    name="membridge",
    version="0.1.0",
    description="Research prototype for heterogeneous GPU I/O caching",
    python_requires=">=3.10",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "torch>=2.1.0",
        "pyyaml>=6.0.1",
    ],
)
