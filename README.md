# Six-axis tabletop arm

Can a student-built arm pick out the right object when someone asks it to “pick up the red block”? This project starts with a smaller question. Given six joint angles, where is the gripper?

## Run the model

From the repository root, run `python3 kinematics.py` with Python 3.9 or newer. No packages or hardware are required. The script checks two reference poses and prints the tool position in millimetres.

| Base angle | X | Y | Z |
| --- | ---: | ---: | ---: |
| 0° | 270 | -50 | 100 |
| 90° | 50 | 270 | 100 |

The other five joints stay at zero. Turning the base by 90° rotates the tool around the vertical axis while preserving its height.

~~~python
from kinematics import pose, xyz

angles = [30, 15, -20, 0, 10, 0]  # degrees, base to wrist
print(xyz(angles))  # position in the base frame, mm
print(pose(angles))  # 4 × 4 transform from tool coordinates to base coordinates
~~~

The model uses illustrative standard Denavit–Hartenberg parameters. It has no motor interface, collision checks or measured joint limits. Do not use these example dimensions to drive hardware.

## Roadmap

- [x] Model forward kinematics and include two reference cases.
- [ ] Measure joint geometry, document zero offsets and compare predicted positions with physical measurements.
- [ ] Test inverse kinematics in simulation with joint limits and unreachable targets.
- [ ] Calibrate a camera against the base frame and locate two or three tabletop objects.
- [ ] Map a short request to a target and simulate a grasp with obstacle checks before any hardware trial.

## Contributing

To report a discrepancy, open an issue with all six angles, the link parameters, the expected tool pose and how you calculated it.
