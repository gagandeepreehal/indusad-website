# INDUS-AD Monocam dataset schema

All Viewer configurations use the technical split `pilot`. Use `recording_id` to join recording-level rows and `recording_id`, `camera_name`, and `frame_id` for sampled-frame joins. The GNSS source tables under `data/tables/gnss/` retain channel information.

## Viewer columns

### `videos`

| Field |
| --- |
| `recording_id` |
| `cam_front_video` |
| `video_url` |
| `video_privacy_status` |

### `gnss`

| Field |
| --- |
| `recording_id` |
| `log_time_of_day_ns` |
| `log_time_offset_ns` |
| `publish_time_of_day_ns` |
| `publish_time_offset_ns` |
| `frame_id` |
| `is_valid` |
| `time_of_day_ns` |
| `time_offset_ns` |
| `utc_time_of_day_ns` |
| `utc_time_offset_ns` |
| `rec_frame_id` |
| `rec_time_of_day_ns` |
| `rec_time_offset_ns` |
| `local_enu_origin_offset_ns` |
| `global_east_m` |
| `global_north_m` |
| `global_up_m` |
| `global_ref_system_type` |
| `latitude_deg` |
| `longitude_deg` |
| `height_m` |
| `local_east_m` |
| `local_north_m` |
| `local_up_m` |
| `pitch_rad` |
| `roll_rad` |
| `yaw_rad` |
| `pitch_variance_rad2` |
| `roll_variance_rad2` |
| `yaw_variance_rad2` |
| `covariance_en` |
| `east_sigma_m` |
| `north_sigma_m` |
| `up_sigma_m` |
| `position_rms` |
| `hdop` |
| `pdop` |
| `vdop` |
| `correction_age_s` |
| `position_fix_type` |
| `rtk_condition` |
| `published_horizontal_resolution_m` |
| `re_init` |
| `vehicle_ref_pt` |
| `velocity_east_mps` |
| `velocity_north_mps` |
| `velocity_up_mps` |

### `semantic_depth`

| Field |
| --- |
| `recording_id` |
| `camera_name` |
| `selected_time_of_day_ns` |
| `recording_offset_ns` |
| `frame_index` |
| `frame_id` |
| `original_width` |
| `original_height` |
| `preview_width` |
| `preview_height` |
| `depth_min_m` |
| `depth_max_m` |
| `semantic_mask` |
| `depth_map` |
