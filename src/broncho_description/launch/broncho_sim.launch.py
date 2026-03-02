import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import Command

def generate_launch_description():
    pkg_share = get_package_share_directory('broncho_description')
    world_file = os.path.join(pkg_share, 'worlds', 'broncho_world.sdf')
    urdf_file = os.path.join(pkg_share, 'urdf', 'broncho.urdf')

    # Run xacro on the URDF
    robot_desc = Command(['xacro ', urdf_file])

    # 1. Start Gazebo
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={'gz_args': f'-r {world_file}'}.items()
    )

    # 2. Publish Robot Description to ROS 2
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        parameters=[{'robot_description': robot_desc}]
    )

    # 3. Spawn the Robot in Gazebo
    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=['-string', robot_desc, '-name', 'bronchoscope', '-z', '0.47'],
        output='screen'
    )

    # 4. Bridge the Camera
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=['/world/broncho_world/model/bronchoscope/link/distal_tip/sensor/cmos_camera/image@sensor_msgs/msg/Image@gz.msgs.Image'],
        output='screen'
    )

    # 5. Spawn Broadcaster
    load_joint_state_broadcaster = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen'
    )

    # 6. Spawn Controller
    load_position_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['position_controller'],
        output='screen'
    )
    

    return LaunchDescription([
        gz_sim, 
        robot_state_publisher, 
        spawn_robot, 
        bridge, 
        load_joint_state_broadcaster, 
        load_position_controller
    ])