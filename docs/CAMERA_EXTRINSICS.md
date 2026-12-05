# Camera extrinsics

Camera centres are in millimetres. The rig axes are X left, Y forward, and Z up. Positive yaw turns right. The tilted front camera points **+4° downward**.

The rig-frame origin is 1546 mm below the front camera centre. `front_reference` has the same axes as the rig frame, with its origin at the front camera centre. It is not an optical frame. Translation is camera centre in the named parent frame, not the world-to-camera projection translation `-R C`.

| Camera | Z yaw right (deg) | X tilt down (deg) | Rig centre (mm) | Front-reference centre (mm) |
|---|---:|---:|---|---|
| cam_front | 0 | 0 | [0,0,1546] | [0,0,0] |
| cam_front_right | 62.5 | 0 | [-651,-50,1546] | [-651,-50,0] |
| cam_front_left | -62.5 | 0 | [651,-50,1546] | [651,-50,0] |
| cam_front_tilted | 0 | 4 | [0,0,1500] | [0,0,-46] |
| cam_rear | 180 | 0 | [0,-2133,1546] | [0,-2133,0] |
| cam_rear_left | -117.5 | 0 | [651,-90,1546] | [651,-90,0] |
| cam_rear_right | 117.5 | 0 | [-651,-90,1546] | [-651,-90,0] |

The X-left/Y-forward/Z-up axes form a **left-handed** frame. The camera mount frame uses the same local axis convention, Y along the viewing direction. Its matrix is defined numerically as `Rz(yaw_right) @ Rx(-tilt_down)` using the conventional sine/cosine matrix formulas. This explicitly makes positive yaw turn Y toward negative X (right), and positive tilt turn Y toward negative Z (down). The signed mounting angles are not an unspecified Rodrigues rotation vector or a generic Euler triple.

The optical frame uses X right / Y down / Z forward. Its optical-to-mount basis matrix is `B = [[-1,0,0],[0,0,1],[0,-1,0]]`. Thus `T_parent_from_camera_optical = T_parent_from_camera_mount @ diag(B,1)`. Optical/rig conversion changes handedness, so its 3×3 block has determinant **−1**. Do not convert that block directly to a unit quaternion or force determinant +1. Mount-to-rig blocks have determinant +1.

All 4×4 matrices are fixed-size float64 lists of 16 values, row-major, for homogeneous column vectors: `p_destination = T_destination_from_source @ p_source`. Matrix translations are millimetres. For metre-valued points, divide only the translation column by 1000. The front-reference-from-front-mount matrix is identity; the front-reference-from-front-optical matrix is the optical basis conversion.

## Added struct

`calibrated_extrinsics` contains:

- `calibration_id`, `camera_name`, `provenance`, `rig_axes`, `optical_axes`, `translation_unit`, `angle_unit`: strings.
- `yaw_right_deg`, `tilt_down_deg`: float64.
- `camera_center_rig_mm`, `camera_center_front_reference_mm`: fixed-size float64[3].
- `T_rig_from_camera_mount`, `T_front_reference_from_camera_mount`, `T_rig_from_camera_optical`, `T_front_reference_from_camera_optical`, `T_camera_optical_from_front_reference`: fixed-size float64[16].

Camera identity is parsed from the explicit calibration `key` prefix before `:`, and checked against the seven names. No array order or camera index is assumed. Each existing calibration row receives the same owner-supplied mounting model for its named camera. Absent cameras receive no invented calibration events. The seven-camera catalog describes the mounting model, not availability in a recording.
