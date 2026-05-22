from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import FindExecutable


def generate_launch_description():
    ur_type = LaunchConfiguration('ur_type')
    tf_prefix = LaunchConfiguration('tf_prefix')

    ur_description_share = FindPackageShare('ur_description')
    xacro_file = PathJoinSubstitution([
        ur_description_share,
        'urdf',
        'ur.urdf.xacro',
    ])

    robot_description_content = Command([
        FindExecutable(name='xacro'),
        ' ',
        xacro_file,
        ' ',
        'name:=ur',
        ' ',
        'ur_type:=',
        ur_type,
        ' ',
        'tf_prefix:=',
        tf_prefix,
        ' ',
        'joint_limit_params:=',
        PathJoinSubstitution([
            ur_description_share,
            'config',
            ur_type,
            'joint_limits.yaml',
        ]),
        ' ',
        'kinematics_params:=',
        PathJoinSubstitution([
            ur_description_share,
            'config',
            ur_type,
            'default_kinematics.yaml',
        ]),
        ' ',
        'physical_params:=',
        PathJoinSubstitution([
            ur_description_share,
            'config',
            ur_type,
            'physical_parameters.yaml',
        ]),
        ' ',
        'visual_params:=',
        PathJoinSubstitution([
            ur_description_share,
            'config',
            ur_type,
            'visual_parameters.yaml',
        ]),
    ])

    robot_description = {
        'robot_description': robot_description_content,
    }

    return LaunchDescription([
        DeclareLaunchArgument(
            'ur_type',
            default_value='ur10',
            description='Universal Robots model type, for example ur10.',
        ),
        DeclareLaunchArgument(
            'tf_prefix',
            default_value='',
            description='Optional TF prefix for all link and joint names.',
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[robot_description],
        ),
        Node(
            package='joint_state_publisher',
            executable='joint_state_publisher',
            name='joint_state_publisher',
            output='screen',
            parameters=[robot_description],
        ),
    ])
