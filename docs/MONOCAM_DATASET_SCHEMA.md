# INDUS-AD Monocam dataset schema

All Viewer configurations use the technical split `pilot`. Use `recording_id` to join recording-level rows and `recording_id`, `camera_name`, and `frame_id` for sampled-frame joins. The GNSS source tables under `data/tables/gnss/` retain channel information.

## File layout and recording manifests

Start from a [recording manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/tree/main/data/manifests). `video.path` identifies the MP4 and `files` lists the companion table and annotation paths. The release inventory is `data/manifests/monocam-pilot-layout.json`.

| Path | Contents |
| --- | --- |
| `data/videos/cam_front/<bucket>/<recording_id>.mp4` | One front-camera MP4 per recording |
| `data/tables/` | Recording metadata, camera frames and messages, keyframes, GNSS, calibrations, sync groups, gap events, and auxiliary messages |
| `data/annotations/camera/` | Frame labels, dense indexes, semantic masks, and depth maps |
| `data/annotations/scenario/` | Traffic density, stop candidates, and obstacle coverage files |
| `data/viewer/` | Parquet backing the three Dataset Viewer configurations |

## Timing and joins

Join recordings by `recording_id`. Join sampled frame labels by `recording_id`, `camera_name`, and `frame_id`. Use the frame index and offset fields for alignment checks.

Time-of-day fields use Asia/Kolkata. The published recording-relative offsets retain the existing recording origin, defined by the minimum log or publish timestamp. Camera and packet timing fields retain their respective time bases. Use a consistent time basis before aligning camera frames and GNSS; source GNSS tables retain the `channel` field.

## GNSS privacy

Filter the source GNSS table under `data/tables/gnss/` to select `gnss` or `rec_gnss`. Global horizontal coordinates use a 1 m grid. Local ENU uses the first camera acquisition as its per-recording origin, indicated by `local_enu_origin_offset_ns`. Check `is_valid` and coordinate availability before trajectory analysis. Calendar dates are removed from published sensor payloads. Missing coordinates are null and marked invalid.

## Camera pseudo-labels

The 10,608 sampled frames have machine-generated semantic, depth, weather, and image-quality outputs. The Viewer gives `depth_min_m` and `depth_max_m` for the per-frame estimated depth range. Pseudo-labels are model estimates.

## Dense archives

Start from `data/annotations/camera/dense-index/` to find the archive and exact member for a semantic mask or depth map. There are 21,216 dense outputs across the 10,608 sampled frames. Some TAR members retain `cam_front_left`; use the stored member path as written.

## Camera and annotation coverage

All 96 recording videos use the published camera name `cam_front`. The release contains 105,692 camera frames and sampled annotation coverage across all 96 recordings. Calibration arrays retain their source values. The recording manifests list unavailable owner-confirmed calibrated extrinsics. Confirm the projection convention for the relevant calibration before using the arrays geometrically.

## Video encoding and lineage

The MP4s use HEVC Main 10, codec tag `hvc1`, and pixel format `yuv420p10le`. Automated face and plate blurring was applied before the final encoding. The example recording manifest describes the final encoding as derived from decoded source pixels; encoding at 10 bits cannot recover precision lost in an 8-bit decode. Use the recording manifests to look up video format and frame counts. Embedded playback depends on HEVC support in the browser.

## Sampling and splits

The Viewer split `pilot` and source label `sample_group=pilot` identify the published data. Define recording-level partitions for evaluation before sampling frames.

## Scenario annotation files

| Table | Contents |
| --- | --- |
| [traffic_density.parquet](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/traffic_density.parquet) | Obstacle-pixel fractions by group, total coverage, and density tag per sampled frame |
| [stops.parquet](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/stops.parquet) | Braking-to-stop candidates with a flag for the sudden-stop subset |
| [sudden_stops.parquet](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/sudden_stops.parquet) | Sudden-stop candidates with evidence from the two-second approach window |
| [recording_coverage.parquet](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/recording_coverage.parquet) | Per-recording camera-label counts, usable GNSS speed duration, and separate event counts |
| [Traffic and stops manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/traffic_and_stops_manifest.json) | Rule parameters, input revision, aggregate counts, and file hashes |

Traffic density is the fraction of image pixels labelled as obstacles. The GNSS screen found **12 braking-to-stop candidates and zero sudden-stop candidates in 1.92 hours of usable GNSS speed data from 84 of 96 recordings**. Join traffic labels by `recording_id`, `camera_name`, and `frame_id`. Join stops by `recording_id`. Event times use the GNSS sensor offset. See the [shared classification thresholds](https://indusad.gagandeepreehal.com/distributions.html#traffic-density-method).

### Obstacle type and distance

Mean image coverage by estimated distance is 0.78% under 10 m, 1.07% from 10 to under 25 m, and 0.61% at 25 m or farther. Distance bands use monocular depth estimates.

[Per-frame obstacle coverage](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/obstacle_coverage.parquet) · [By obstacle type](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/obstacle_type.csv) · [By estimated distance](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/obstacle_distance.csv) · [By type and distance](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/obstacle_type_and_distance.csv) · [Method](https://indusad.gagandeepreehal.com/distributions.html#obstacle-distance-method) · [Manifest on Hugging Face](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/annotations/scenario/obstacle_coverage_manifest.json)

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
