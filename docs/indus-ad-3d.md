# INDUS-AD 3D: LiDAR companion to INDUS-AD

INDUS-AD 3D contains **76,052 indexed LiDAR scans from eight shared recordings**, with 31 payload TAR shards and approximately **29.61 GB of published data**.

[INDUS-AD](https://indusad.gagandeepreehal.com/docs/indus-ad.html) is the main multi-camera release. [INDUS-AD Monocam](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html) adds single-camera recordings, and [INDUS-AD 3D](https://indusad.gagandeepreehal.com/docs/indus-ad-3d.html) adds LiDAR scans for eight recordings already in the main release. See the [combined three-release figures](https://indusad.gagandeepreehal.com/docs/indus-ad.html#release-breakdown).

![Seven-camera rig and Ouster OS1-128 LiDAR mounting diagram.](https://huggingface.co/datasets/gagandeepreehal/indus-ad-assets/resolve/0b23b5eae4a7031ebc2a33b3bf3ebdc7b3fbf3af/assets/car_seven_cameras_lidar_corrected.png)

*Mounting schematic. [Open the paired camera and LiDAR preview on Hugging Face](https://huggingface.co/datasets/gagandeepreehal/indus-ad-assets/blob/main/assets/3d/indus-ad-3d-hero.png).*

## Example scan and camera frame

![LiDAR scan shown in perspective and bird’s-eye view.](https://huggingface.co/datasets/gagandeepreehal/indus-ad-assets/resolve/main/assets/3d/indus-ad-3d-scan-better.png)

*Scan 50 from recording `13-58-22.898-26baac652baff76ab3b5eed15a059659`. The preview plots the first three little-endian float32 values of each 20-byte point sample as XYZ.*

![Front-camera frame from the same recording as the LiDAR example.](https://huggingface.co/datasets/gagandeepreehal/indus-ad-assets/resolve/main/assets/3d/indus-ad-3d-camera-better.jpg)

*Front-camera frame 49 from the same recording is about 46.2 ms earlier on the recording timeline. The match uses time only.*

## At a glance

| Resource | This release |
| --- | ---: |
| Shared recordings | 8 |
| Indexed LiDAR scans | 76,052 |
| LiDAR payload tar shards | 31 |
| Scan index Parquet files | 8 |
| Calibration Parquet files | 8 |
| Recording index Parquet files | 1 |

## Scan metadata

Scans pair compressed point data with JSON sidecars. The Ouster OS1-128 Rev7 uses the `RNG19_RFL8_SIG16_NIR16` single-return profile. Calibration tables include beam angles and sensor transforms. The internal IMU configuration is available in metadata.

See the [metadata schema](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d/blob/main/collateral/lidar-extraction/metadata.schema.json), [source protobuf descriptor](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d/blob/main/collateral/lidar-extraction/schemas/4d4b9f718f6f32bc77888f9af0188dc39fb130bfe601450e59aef1777cc26445.descriptor.pb), and [reader example](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d/blob/main/collateral/lidar-extraction/read_scan.py).

## Use alongside INDUS-AD

Request access to both [INDUS-AD](https://huggingface.co/datasets/gagandeepreehal/indus-ad) and this release. Join scans to camera and GNSS rows by `recording_id`, then match timestamps. Use `asset_path`, `points_member`, and `metadata_member` to read a scan.

| Shared recording example | LiDAR index | Camera frame metadata |
| --- | --- | --- |
| `13-58-22.898-26baac652baff76ab3b5eed15a059659` | [230 scan rows](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d/blob/main/data/tables/lidar-scans/bucket=8e/part-13-58-22.898-26baac652baff76ab3b5eed15a059659.parquet) | [229 `cam_front` frames](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/tables/camera-frames/camera%3Dcam_front/bucket%3D8e/part-13-58-22.898-26baac652baff76ab3b5eed15a059659.parquet) |

Points use the native LiDAR frame. For projection, use the [mounting geometry](https://indusad.gagandeepreehal.com/docs/SENSOR_MOUNTING_GEOMETRY.html) and per-recording calibration. Camera-to-LiDAR projection accuracy has not been validated.

## Dataset files and reproducibility

```text
data/
  lidar/bucket=<id>/<recording_id>/part-*.tar
  manifests/lidar-extraction.jsonl
  tables/
    lidar-scans/bucket=<id>/part-<recording_id>.parquet
    lidar-calibrations/bucket=<id>/part-<recording_id>.parquet
    recordings/recordings.parquet
collateral/lidar-extraction/schemas/*.descriptor.pb
```

TAR members use `*.points.bin.zst` for point bytes and `*.metadata.json` for scan metadata. The [extraction manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d/blob/main/data/manifests/lidar-extraction.jsonl) lists paths and checksums.

### LiDAR metadata and timing

`time_of_day_ns` is scan time in Asia/Kolkata. `time_offset_ns` aliases `sensor_time_offset_ns`. These offsets can be negative and remain continuous across midnight. The offset is a time reference for a recording.

Column times use the LiDAR's internal oscillator. Nonzero values are relative to the first valid column time in each recording. Missing column times are null.

Each scan sidecar is UTF-8 JSON with `schema_version` 1. Use the calibration table to read the associated calibration fields. Point coordinates use the native LiDAR frame.

## Dataset Viewer

Both Viewer configurations use the technical split name `train`.

| Configuration | Row represents | Contents |
| --- | --- | --- |
| `default` | One recording | Recording identity, scan count, and recording-level extraction metadata |
| `lidar_scans` | One LiDAR scan | Scan identity, timestamps, calibration ID, and TAR member paths |

See the [Viewer column tables](https://indusad.gagandeepreehal.com/docs/LIDAR_DATASET_SCHEMA.html#viewer-columns) for every published field.

For full point data, download the TAR shard listed in the scan row.

<a id="access-and-license"></a>

## Access

Request access on [Hugging Face](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d). Camera and GNSS data for the shared recordings are available separately in [INDUS-AD](https://huggingface.co/datasets/gagandeepreehal/indus-ad).

## Limitations and responsible use

This release contains LiDAR scans and calibration. 3D object labels are unavailable. The paired example uses timestamps to associate the scan and camera frame. Camera-to-LiDAR projection accuracy remains unvalidated.

Follow the [privacy and takedown policy](https://indusad.gagandeepreehal.com/docs/DATASET_PRIVACY_AND_TAKEDOWN.html). For a privacy or takedown report, email [indus-ad@gagandeepreehal.com](mailto:indus-ad@gagandeepreehal.com) and include the dataset name and recording ID or file path, if available.

## License

Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit the source and indicate changes. Commercial use is prohibited.

## Citation

```bibtex
@dataset{indus_ad_3d_2026,
  author    = {Gagandeep Reehal},
  title     = {INDUS-AD 3D: LiDAR companion to INDUS-AD},
  year      = {2026},
  publisher = {Gagandeep Reehal},
  url       = {https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d}
}
```

## Authorship and maintenance

**Author and publisher: Gagandeep Reehal.**

Use the [repository discussions](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d/discussions) for non-sensitive questions and corrections.
