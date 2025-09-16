# TurtleBot3 Navigation in ROS2 with Dynamic Obstacles

## Installing and Building the Workspace

To install, run the following:

```bash
git clone https://github.com/dallam0412/dynamic_obstacles.git
cd dynamic_obstacles
colcon build --symlink-install
source install/setup.bash
```

## Running turtlebot:

follow the steps mentioned in turtlebot3 documentation for navigation. no changes. Make sure to export only **waffle** model, since only those parameters were tuned.

## to spawn the block:

run the following in the new terminal after sourcing ros2 and the workspace.

```
ros2 run gazebo_ros spawn_entity.py -entity sliding_box1 -file <location>/<of>/<the>/<workspace>/turtlebot3_ws/src/moving_box/models/box/model.sdf   -x -0.7 -y -0.5 -z 0.0   -robot_namespace box
```
to move the box
```
ros2 run moving_box oscillator --ros-args -p topic:=/box/gazebo_ros_force
```

make sure the robot_namespace and topic name namespace is the same.