from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    pkg_share = get_package_share_directory('plan_env')
    param_file = os.path.join(pkg_share,'config','esdf_map_setting.yaml')

    node = Node(
        package='plan_env',
        executable='esdf_map_node',
        name='esdf_map_node',
        parameters=[param_file],
        output='screen',
    )

    return LaunchDescription([node])