# Sensor and timing conventions

## Sensor hardware

| Sensor | Published model | Specifications and capture settings |
| --- | --- | --- |
| Surround cameras | Sensing World SG2-AR0233C-5200-G2A-H120UA | onsemi AR0233 color CMOS, 1920×1080 at up to 30 fps, rolling shutter and GMSL2. 118.4° horizontal and 62.6° vertical field of view, f/2.0, 3.04 mm effective focal length, −62% maximum optical distortion, IP67 enclosure, and AA lens mount. |
| GNSS/IMU | Trimble BX992 with two Trimble LV59 antennas | Dual-antenna GNSS/INS with integrated inertial navigation. The rig used RTK corrections from a continuously operating reference station (CORS) network. |
| LiDAR | Ouster OS1-128 Rev7 | 128 channels. [INDUS-AD 3D](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d) publishes scans from eight shared recordings using the `RNG19_RFL8_SIG16_NIR16` single-return profile. |

See the [sensor mounting geometry](SENSOR_MOUNTING_GEOMETRY.md) for sensor positions and the [camera timing](#camera-timing) section for the recorded cadence.

Manufacturer references: [Sensing World camera family](https://www.sensing-world.com/en/h-pd-18.html), [H120UA lens table, p. 4](https://www.asmec.co.jp/file.upload/images/Gid2020Pdf_SG2-AR0233C-5200-G2A-Hxxx_en.pdf#page=4), [Ouster OS1 Rev7](https://docs.ouster.com/sensor-docs/hardware/os1-overview), [Trimble BX992](https://oemgnss.trimble.com/en/products/receiver-enclosures/bx992), and [Trimble LV59](https://oemgnss.trimble.com/en/products/antennas/lv59).

## Cameras

INDUS-AD includes six untilted cameras in all 1,469 recordings. `cam_front_tilted` is available in 1,113 recordings. Each available recording-camera pair has one HEVC MP4. Read camera identity from the published camera field.

## Camera timing

The capture rig used Precision Time Protocol (PTP) to synchronize camera and GNSS timing. For frame-to-pose joins, use the published camera and GNSS offset fields and check the join tolerance for the recording.

The cameras use hardware triggering and record at about 10 FPS. Use frame timestamps for alignment because cadence varies. Across 3,028,347 camera groups, the earliest-to-latest timestamp spread was 0.020 ms at the median and 0.025 ms at the 95th percentile. The 40,689 groups above 20 ms all occur in seven-camera recordings. These statistics measure timestamp spread within a batch. Use the [recording quality table](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/collateral/recording_quality_summary.parquet) to choose a tolerance for your application.

## Calibration

Read intrinsics from `fields_json.intrinsic` and mounting transforms from `calibrated_extrinsics`. The `key` prefix identifies the camera in calibration rows. The devkit uses `intrinsic_image_transform: "resize"` for the 1920×1080 to 1280×720 resize. See [camera intrinsics](CAMERA_INTRINSICS.md), [camera extrinsics](CAMERA_EXTRINSICS.md), and [sensor mounting geometry](SENSOR_MOUNTING_GEOMETRY.md).

## GNSS channels and timestamp fields

The Viewer combines `gnss` (15,317,896 live pose messages) and `rec_gnss` (3,055,130 recorded pose messages) and omits the channel column. For trajectories or rates, filter the `channel` field in `data/tables/gnss/`.

```python
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

messages = pq.ParquetFile("selected-gnss.parquet").read()
live = messages.filter(pc.equal(messages["channel"], pa.scalar("gnss")))
recorded = messages.filter(pc.equal(messages["channel"], pa.scalar("rec_gnss")))
```

| Domain | Time of day | Offset |
| --- | --- | --- |
| Logging | `log_time_of_day_ns` | `log_time_offset_ns` |
| Publishing | `publish_time_of_day_ns` | `publish_time_offset_ns` |
| Sensor message | `time_of_day_ns` | `time_offset_ns` |
| UTC field | `utc_time_of_day_ns` | `utc_time_offset_ns` |
| Receiver field | `rec_time_of_day_ns` | `rec_time_offset_ns` |

The devkit uses camera `rec_time_offset_ns` and main GNSS `time_offset_ns`. Use `recording_id` and compatible timing fields for joins. Check validity, timestamp order, duplicates, and gaps by recording and channel before interpolating. Time-of-day values can wrap. See [timing and trimming](DEVKIT_TIMING_POLICY.md).

Local ENU is per recording. Resolve origins before combining trajectories. Global ENU and latitude/longitude are published at approximately 1 m horizontal resolution. A row can carry coordinates while `is_valid` is false. The Viewer exposes local ENU as `local_east_m`, `local_north_m`, and `local_up_m`; source tables can store them as nested fields.
