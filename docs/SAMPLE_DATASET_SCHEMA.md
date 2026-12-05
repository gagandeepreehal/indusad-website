# INDUS-AD Sample dataset schema

The sample uses the [Multicam table schemas](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html) and preserves the original recording IDs. See the [sample README](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html) for access and download instructions.

## Selection and coverage

Eight complete recordings were selected for download size, six-camera coverage, sampled multi-camera labels, and a range of times of day. The selection is suited to testing workflows. Model weather labels were used in selection. See the [sample manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/blob/main/sample-manifest.json) for the recording IDs and selection method.

All eight recordings include six surround cameras. Seven include the tilted-front camera. The sample contains 55 videos, 60,224 GNSS messages, and 140 sampled frames with 140 semantic masks and 140 depth maps.

## File layout and manifests

| Location | Contents |
| --- | --- |
| `sample-manifest.json` | Recording IDs, snapshot provenance, and dataset file sizes and SHA-256 checksums |
| `data/metadata.jsonl` | Recording-level rows with camera MP4 paths relative to `data/` |
| `data/videos/<camera>/<bucket>/<recording_id>.mp4` | Face- and plate-blurred camera video |
| `data/tables/` | Camera frames, camera messages, calibration, GNSS, gap events, sync groups, and recording metadata |
| `data/annotations/camera/` | Frame labels, dense index, semantic masks, and depth maps |
| `data/viewer/` | Parquet tables behind the Viewer configurations |
| `examples/quickstart.py` | Front-camera or six-view preview from a local download |

The manifest records the parent revision at the time the sample was assembled. Use the sample’s own files to reproduce the preview.

## Dataset Viewer

| Configuration | Row represents | Join keys or role |
| --- | --- | --- |
| `videos` | Recording | `recording_id` and available camera video columns |
| `camera_annotations` | Sampled camera frame | Recording, camera, frame ID, and recording-relative time |
| `gnss` | GNSS message | Recording, timing, pose, motion, and accuracy fields |
| `semantic_depth` | Sampled camera frame | Recording, camera and frame keys, previews, and estimated depth range |

The split name `train` and the `sample_group` directories label publication and annotation sampling. Define recording-level partitions for experiments. See [Multicam Viewer field definitions](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#viewer-columns).

## Timing and joins

Join recording-level files by `recording_id`. To join a sampled camera label, use the recording ID, camera name, and frame identity. For camera-to-pose alignment, use camera `rec_time_offset_ns` and main GNSS sensor `time_offset_ns`. Check timestamps and validity before interpolation. See the [timing and trimming policy](https://indusad.gagandeepreehal.com/docs/DEVKIT_TIMING_POLICY.html).

## GNSS privacy

The source GNSS Parquet retains `channel`. Filter for `gnss` or `rec_gnss` as required. The sample retains the parent release’s privacy transformation, including global horizontal coordinates published at about 1 m resolution and recording-local ENU values. See [GNSS privacy details](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#gnss-privacy).

## Camera annotations and dense archives

Sampled frames have model-generated semantic, depth, weather, and image-quality labels. Use the dense index under `data/annotations/camera/dense-index/` to resolve the archive path and exact member name. Viewer previews are intended for browsing. Use per-recording calibrations and the [parent sensor specifications](https://indusad.gagandeepreehal.com/docs/SENSOR_AND_TIMING_CONVENTIONS.html#sensor-hardware) for geometric work.

## Preview workflow

[Download the preview inputs](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#download-one-camera-video) after access is approved. The script reads the local metadata, the selected recording’s GNSS table, the camera-annotation Viewer table, and the requested MP4s. It uses `ffmpeg` to extract a frame five seconds into each video and combines the decoded images in `sample-preview/preview.jpg`. Use `--surround` to assemble six views. Use the published timestamps for temporal joins.

[Privacy and takedown policy](https://indusad.gagandeepreehal.com/docs/DATASET_PRIVACY_AND_TAKEDOWN.html) · [Third-party notices](https://indusad.gagandeepreehal.com/docs/THIRD_PARTY_NOTICES.html).
