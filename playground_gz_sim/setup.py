import os
from glob import glob

from setuptools import find_packages, setup

package_name = "playground_gz_sim"


def get_model_data_files() -> list[tuple[str, list]]:
    """Get a list of all targets & sources needed for building custom gazebo models"""
    data_files = []
    share_dir = os.path.join("share", package_name)

    # Walk models directory for all files
    for root, _, files in os.walk("models"):
        if not files:
            continue

        # Map source files to target share directory
        sources = [os.path.join(root, file) for file in files]
        target = os.path.join(share_dir, root)
        data_files.append((target, sources))

    return data_files


setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name), glob("description/*")),
        (os.path.join("share", package_name), glob("launch/*.launch.py")),
        (os.path.join("share", package_name), glob("config/*")),
        (os.path.join("share", package_name, "worlds"), glob("worlds/*")),
    ]
    + get_model_data_files(),
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Justin Rivera",
    maintainer_email="jusrivera028@gmail.com",
    description="Gazebo Simulation",
    license="TODO: License declaration",
    extras_require={
        "test": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": [
            "pointcloud_corrector=playground_gz_sim.point_cloud_corrector:main"
        ],
    },
)
