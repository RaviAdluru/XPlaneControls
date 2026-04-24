from setuptools import setup, find_packages

setup(
    name="xplane-controls",
    version="0.1.0",
    description="Python framework for controlling aircraft in X-Plane 12",
    python_requires=">=3.10",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=["pyyaml>=6.0"],
)
