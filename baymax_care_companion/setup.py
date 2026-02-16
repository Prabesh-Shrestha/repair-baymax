from setuptools import setup

package_name = "baymax_care_companion"

setup(
    name=package_name,
    version="0.0.1",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        ("share/" + package_name + "/launch", ["launch/baymax_pipeline.launch.py"]),
        ("share/" + package_name + "/config", ["config/params.yaml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="You",
    maintainer_email="you@example.com",
    description="Baymax ROS2 Care Companion: vitals -> filter -> triage",
    license="MIT",
    entry_points={
        "console_scripts": [
            "baymax_vitals_pub = baymax_care_companion.baymax_vitals_pub:main",
            "baymax_filter_node = baymax_care_companion.baymax_filter_node:main",
            "baymax_triage_node = baymax_care_companion.baymax_triage_node:main",
        ],
    },
)
