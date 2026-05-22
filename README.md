# ur10_foxglove_demo

Headless ROS 2 Jazzy demo package for viewing a Universal Robots UR10 in Foxglove.

This package publishes the UR10 robot description, joint states, and TF frames without starting any desktop GUI tools. It is intended for servers, remote machines, containers, and other environments without `DISPLAY`.

## What it starts

- `robot_state_publisher`
- `joint_state_publisher`

It does not start RViz, Qt, `joint_state_publisher_gui`, or any other GUI component.

## How it works

The launch file renders the upstream Universal Robots xacro from `ur_description`:

```text
/opt/ros/jazzy/share/ur_description/urdf/ur.urdf.xacro
```

For UR10, it uses the original upstream config files:

- `/opt/ros/jazzy/share/ur_description/config/ur10/joint_limits.yaml`
- `/opt/ros/jazzy/share/ur_description/config/ur10/default_kinematics.yaml`
- `/opt/ros/jazzy/share/ur_description/config/ur10/physical_parameters.yaml`
- `/opt/ros/jazzy/share/ur_description/config/ur10/visual_parameters.yaml`

Keeping the upstream `visual_parameters.yaml` is important because it contains the visual mesh origins used to place each mesh relative to its link frame. Replacing it with an incomplete file can make the robot appear as an exploded view in Foxglove.

## Requirements

- Ubuntu 24.04
- ROS 2 Jazzy
- Foxglove on your local or remote machine

Install ROS dependencies:

```bash
sudo apt update
sudo apt install \
  ros-jazzy-ur-description \
  ros-jazzy-xacro \
  ros-jazzy-robot-state-publisher \
  ros-jazzy-joint-state-publisher \
  ros-jazzy-foxglove-bridge
```

## Build

Clone or place this package in a ROS 2 workspace, then build it:

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select ur10_foxglove_demo
```

## Run

Terminal 1, start Foxglove Bridge:

```bash
source /opt/ros/jazzy/setup.bash
ros2 launch foxglove_bridge foxglove_bridge_launch.xml port:=8765 address:=0.0.0.0
```

Terminal 2, start the UR10 publishers:

```bash
source ~/ros2_ws/install/setup.bash
ros2 launch ur10_foxglove_demo ur10_headless.launch.py ur_type:=ur10
```

The launch publishes:

- `/robot_description`
- `/joint_states`
- `/tf`
- `/tf_static`

## Foxglove setup

Connect Foxglove to the bridge:

```text
ws://<server-ip>:8765
```

In the 3D panel:

- Fixed Frame: `base_link`
- TF: enabled
- Robot model source: ROS robot description
- Joint states topic: `/joint_states`

If Foxglove runs on the same machine as ROS, use:

```text
ws://localhost:8765
```

## Verify

```bash
source ~/ros2_ws/install/setup.bash
ros2 topic list
ros2 topic echo /joint_states --once
ros2 topic echo /robot_description --once
```

Expected topics include:

- `/robot_description`
- `/joint_states`
- `/tf`
- `/tf_static`

## Troubleshooting

If the robot appears as separated or incorrectly offset meshes, verify that `visual_params` points to the upstream UR file:

```text
/opt/ros/jazzy/share/ur_description/config/ur10/visual_parameters.yaml
```

If Foxglove cannot connect from another machine, check firewall rules and confirm that the bridge was started with:

```bash
address:=0.0.0.0
```

## License

Apache-2.0. See [LICENSE](LICENSE).
