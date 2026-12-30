# JointScout

Check robot descriptions before a simulator import. A small Python CLI reads expanded URDF files locally and produces a connection table and actionable findings. No ROS, GPU, simulator or pip dependencies.

## Try it in one minute

Open demo.html for the sample report. From the extracted directory with Python 3.10+ run

```sh
python jointscout.py examples/broken.urdf --html review.html
python jointscout.py examples/gripper.urdf --json
python -m unittest -v
```

On Windows you can substitute py for python. Use a fresh name for every HTML report. The broken example intentionally exits with 1. Correct the child link from rigth to right and restore the right axis to 0 -1 0. The extra root disappears with the spelling fix. Compare against gripper.urdf.

## Your own robot

```sh
python jointscout.py path/to/robot.urdf --html robot-review.html
```

For a combined arm and gripper export, inspect the joint connecting the wrist to the gripper mount. If the gripper is disconnected, look for a second root. Expand Xacro first. Use trusted local XML only. Models stay local. Reports include model names and topology, so review before sharing.

## Checks and limitations

Checks include duplicate or empty link and joint names, link references, multiple incoming joints, root count, cycles, joint types, supplied movement axes, explicit revolute and prismatic ranges, and supplied masses. The project uses conservative conventions. Some parsers accept implicit bounds or non-unit axes. A missing axis is allowed.

Exit 0 means no findings, 1 means findings, 2 indicates a usage, parsing or file error. JSON includes robot, links, roots, joints and issues. For a CI check, run the CLI against a tracked model after tests.

This is a partial lint pass. It does not verify mesh paths, inertia tensors, collisions, dynamics, controller limits or hardware safety. The fixtures are synthetic kinematic examples. See CONTRIBUTING.md and LAUNCH.md.
