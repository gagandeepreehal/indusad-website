# Dataset schema and annotation coverage

| Configuration | Row meaning | Reported rows |
| --- | --- | ---: |
| videos | One recording with seven camera slots | 1,469 |
| camera_annotations | One sampled camera frame with weak pseudo-labels | 34,306 |
| gnss | One GNSS message | 18,373,026 |
| semantic_depth | One sampled frame with display previews | 34,306 |

Viewer configurations use the technical split name `train`. The annotation folders use `sample_group=`; the legacy Parquet `split` field stores that sampling group. Neither defines a benchmark partition.

Annotations cover 3,169 of 9,927 video streams. All 34,306 labelled frames have a semantic mask and depth map in the dense archives. Use the [per-stream coverage table](../collateral/annotation-coverage.csv) or [coverage summary](../collateral/annotation-coverage.json) to check availability. Semantic masks, depth maps, and weather scores are model estimates. Use dense archives for full-resolution data and the Viewer for previews.

Join camera annotations and dense indexes by `recording_id`, `camera_name`, and `frame_id`. Check uniqueness and coverage before joining the source frame tables.

The GNSS Viewer flattens coordinates and combines both GNSS channels. Use the source tables and their `channel` field for channel-specific trajectories. See [sensor and timing conventions](SENSOR_AND_TIMING_CONVENTIONS.md).

## Viewer columns

### gnss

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

### camera_annotations

| Field |
| --- |
| `recording_id` |
| `camera_name` |
| `selected_time_of_day_ns` |
| `recording_offset_ns` |
| `frame_index` |
| `frame_id` |
| `sample_kind` |
| `window_id` |
| `decoded_width` |
| `decoded_height` |
| `semantic_fractions` |
| `drivable_fraction` |
| `lane_marking_fraction` |
| `person_rider_fraction` |
| `two_wheeler_fraction` |
| `four_wheeler_fraction` |
| `building_fraction` |
| `vegetation_fraction` |
| `sky_fraction` |
| `depth_p10` |
| `depth_p50` |
| `depth_p90` |
| `weather_clear_probability` |
| `weather_overcast_probability` |
| `weather_rain_probability` |
| `weather_fog_probability` |
| `weather_low_light_probability` |
| `weather_uncertain_mixed_probability` |
| `weather_label` |
| `weather_confidence` |
| `weather_margin` |
| `weather_uncertain` |
| `luminance_mean` |
| `luminance_p05` |
| `luminance_p95` |
| `contrast_std` |
| `saturation_mean` |
| `laplacian_variance` |
| `dark_fraction` |
| `overexposed_fraction` |

### semantic_depth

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

### videos

| Field |
| --- |
| `recording_id` |
| `cam_front_video` |
| `cam_front_left_video` |
| `cam_front_right_video` |
| `cam_front_tilted_video` |
| `cam_rear_video` |
| `cam_rear_left_video` |
| `cam_rear_right_video` |
| `cam_front_video_privacy_status` |
| `cam_front_left_video_privacy_status` |
| `cam_front_right_video_privacy_status` |
| `cam_front_tilted_video_privacy_status` |
| `cam_rear_video_privacy_status` |
| `cam_rear_left_video_privacy_status` |
| `cam_rear_right_video_privacy_status` |

## Source tables

See the [column dictionary](TABLE_COLUMN_DICTIONARY.md), [camera extrinsics](CAMERA_EXTRINSICS.md), and [devkit timing and trimming policy](DEVKIT_TIMING_POLICY.md).

## Scenario annotation tables

[Traffic and stop annotations](https://huggingface.co/datasets/gagandeepreehal/indus-ad/tree/main/data/annotations/scenario) provide sampled-frame obstacle fractions, density tags, and GNSS braking-to-stop candidates. `stops.parquet` flags the sudden-stop subset with `is_sudden_stop_candidate`. `sudden_stops.parquet` provides the shorter-window evidence for that subset. `recording_coverage.parquet` records usable speed duration and both event counts per recording. See the [distribution methods](https://indusad.gagandeepreehal.com/distributions.html#stop-candidate-method) for thresholds and the [scenario files guide](https://indusad.gagandeepreehal.com/docs/indus-ad.html#scenario-files) for the time base and join keys.

[Obstacle coverage tables](https://huggingface.co/datasets/gagandeepreehal/indus-ad/tree/main/data/annotations/scenario) add per-frame coverage in three estimated distance bands. Fractions use the full image as denominator. Join to the scenario tables by `recording_id`, `camera_name`, and `frame_id`. The CSV summaries report coverage by type and distance.

## Sensor timing, privacy, and annotations

### Timing and joins

**Devkit timing defaults for all recordings:** cameras use payload `rec_timestamp` (`rec_time_offset_ns`); main `gnss` uses sensor `timestamp` (`time_offset_ns`). Untimed quality-flagged GNSS messages mark excluded gaps rather than rejecting an otherwise usable recording. Leading portions are trimmed from exports, internal gaps are excluded, and retained timestamps are unchanged. See [exact fields, verified missing messages and trimming policy](https://indusad.gagandeepreehal.com/docs/DEVKIT_TIMING_POLICY.html).

Recording IDs and paths are date-free. Tables retain time-of-day nanoseconds and recording-relative offsets for alignment.

The cameras use hardware triggering and record at about 10 FPS. Across 3,028,347 decoded camera groups, timestamp spread was 0.020 ms at the median and 0.025 ms at the 95th percentile. See the [sensor reference](https://indusad.gagandeepreehal.com/docs/SENSOR_AND_TIMING_CONVENTIONS.html).

The cadence and spread figures describe source per-camera timestamps; devkit synchronization and exported camera times use the recorded-camera field described above.

Join by recording, camera identity, and compatible published timestamps, accounting for missing streams and gaps.

### GNSS privacy

The combined GNSS Viewer contains **15,317,896 `gnss` messages and 3,055,130 `rec_gnss` messages**. For stream-specific rates and trajectories, use `data/tables/gnss/` and filter its `channel` column. The flattened Viewer omits this field.

GNSS publication follows these rules:

- precise local ENU coordinates remain fully precise;
- global ENU and global latitude/longitude are published at approximately 1 m horizontal resolution;
- height is retained;
- sensor-quality and RTK diagnostics such as east/north sigma, position RMS, HDOP, and fix type are retained;
- `published_horizontal_resolution_m` records the 1.0 m publication resolution;
- rows with missing source coordinate objects remain null and invalid—coordinates are never invented; `is_valid=false` can also occur on rows that still contain sensor-reported coordinates.

### Camera pseudo-labels

The frame-label tables contain model-generated weak pseudo-labels and summary features, not human ground truth. They include semantic class fractions, metric-depth summaries, weather probabilities, image-quality values, timing/join keys, and archive members.

See the [third-party notices](https://indusad.gagandeepreehal.com/docs/THIRD_PARTY_NOTICES.html) for upstream attribution and licensing.

### Dense archives

The dense index maps frame rows to full-resolution semantic or depth members stored in TAR archives.

The `semantic_depth` Viewer configuration provides 320×180 display previews for all 34,306 paired semantic masks and depth maps. The `semantic_mask` image column preserves class IDs as palette indices. The `depth_map` image column visualizes the normalized 16-bit map, while `depth_min_m` and `depth_max_m` give its corresponding metric range. These previews are for browsing—the authoritative 1280×720 `uint8` semantic masks and `uint16` depth maps remain in the dense TAR archives.

### Camera and annotation coverage

| Camera | Recordings with video | Missing recordings |
| --- | ---: | ---: |
| `cam_front` | 1,469 | 0 |
| `cam_front_left` | 1,469 | 0 |
| `cam_front_right` | 1,469 | 0 |
| `cam_front_tilted` | 1,113 | 356 |
| `cam_rear` | 1,469 | 0 |
| `cam_rear_left` | 1,469 | 0 |
| `cam_rear_right` | 1,469 | 0 |

Missing camera slots are null.

The release has 34,306 sampled frame labels across 3,169 of 9,927 video streams, about 0.16% of estimated frames. The front camera accounts for 31,434 labels and has labels in every recording. Each label has a semantic and depth archive reference. See [per-stream coverage](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/collateral/annotation-coverage.csv), the [audit summary](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/collateral/annotation-coverage.json), and [join examples](https://github.com/gagandeepreehal/indus-ad-devkit/blob/main/docs/annotation-coverage.md).
