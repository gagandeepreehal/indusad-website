# Sensor mounting geometry

Positions are in metres from the `cam_front` centre. X points left, Y forward, and Z up. The rig IMU shares the origin. Its rotation is unspecified. See the [machine-readable mounting reference](../collateral/sensor_mounting_geometry.json).

| Sensor | Position [X, Y, Z] (m) | Source rotation parameter |
| --- | --- | --- |
| `cam_front` | [0.000, 0.000, 0.000] | Reference rotation 0° |
| `cam_front_tilted` | [0.000, 0.000, -0.046] | Rx(+5°) |
| `cam_front_right` | [-0.651, -0.050, 0.000] | Rz(+62.5°) |
| `cam_front_left` | [0.651, -0.050, 0.000] | Rz(-62.5°) |
| `cam_rear` | [0.000, -2.133, 0.000] | Rz(+180°) |
| `cam_rear_left` | [0.651, -0.090, 0.000] | Rz(-117.5°) |
| `cam_rear_right` | [-0.651, -0.090, 0.000] | Rz(+118.5°) |
| Rig IMU | [0, 0, 0] | Unspecified |
| OS1-128 LiDAR | [0, -0.545, +0.334] | Pitch magnitude approximately 4°; sign unspecified |

These are mounting-reference angles. For calibration-table transforms, use the [extrinsics overlay](CAMERA_EXTRINSICS.md), which specifies +4° downward for `cam_front_tilted` and +117.5° yaw for `cam_rear_right`.

## Ground heights and LiDAR offsets

- Normal front camera: **1.546 m** above ground.
- Tilted front camera: **1.500 m** above ground (`1.546 - 0.046`).
- LiDAR: **1.880 m** above ground, derived from **0.380 m above the tilted camera** (`1.500 + 0.380`). Its rebased Z is `1.880 - 1.546 = 0.334 m`.
- LiDAR is **0.545 m behind the tilted camera** (negative Y); its X offset is explicitly **0 m**. Relative to the tilted camera it is `[0, -0.545, +0.380] m`.

## LiDAR internal transforms

These transforms are between internal OS1-128 frames. Translations in this table are in millimetres.

| Direction | R | Translation (mm) |
| --- | --- | --- |
| Beam → LiDAR | identity | [16.721, 0, 0] |
| LiDAR → sensor | diag(-1, -1, 1) | [0, 0, 38.195] |
| Internal IMU → sensor | identity | [-2.441, -9.725, 7.533] |

Use the mounting offsets above for rig geometry. The internal IMU here is part of the LiDAR and is distinct from the rig IMU.
