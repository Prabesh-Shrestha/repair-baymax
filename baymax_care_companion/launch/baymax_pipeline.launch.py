from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    params = "share/baymax_care_companion/config/params.yaml"

    return LaunchDescription([

        Node(
            package="baymax_care_companion",
            executable="baymax_vitals_pub",
            parameters=[params],
            output="screen",
        ),

        Node(
            package="baymax_care_companion",
            executable="baymax_filter_node",
            parameters=[params],
            output="screen",
        ),

        Node(
            package="baymax_care_companion",
            executable="baymax_triage_node",
            parameters=[params],
            output="screen",
        ),

    ])
