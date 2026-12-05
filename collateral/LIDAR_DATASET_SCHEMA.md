# INDUS-AD 3D dataset schema

Use `recording_id` to join recording and scan rows. For each scan, `asset_path` identifies the TAR shard, and `points_member` and `metadata_member` identify the files inside it. See [decoded LiDAR metadata](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d/blob/main/collateral/lidar-extraction/DECODED_METADATA.md) for sidecar fields and timestamp conventions.

## Viewer columns

### `default`

| Field |
| --- |
| `archive_count` |
| `calibration_count` |
| `calibration_table_path` |
| `first_sensor_time_of_day_ns` |
| `first_sensor_time_offset_ns` |
| `last_sensor_time_offset_ns` |
| `payload_bytes` |
| `recording_id` |
| `scan_count` |
| `scan_index_path` |

### `lidar_scans`

| Field |
| --- |
| `recording_id` |
| `scan_index` |
| `frame_id` |
| `sequence` |
| `time_offset_ns` |
| `asset_path` |
| `points_member` |
| `metadata_member` |
| `points_sha256` |
| `metadata_sha256` |
| `points_bytes` |
| `decoded_bytes` |
| `columns_per_frame` |
| `pixels_per_column` |
| `rings` |
| `lidar_mode` |
| `udp_profile_lidar` |
| `compression` |
| `calibration_id` |
| `sensor_time_of_day_ns` |
| `sensor_time_offset_ns` |
| `log_time_of_day_ns` |
| `log_time_offset_ns` |
| `publish_time_of_day_ns` |
| `publish_time_offset_ns` |
