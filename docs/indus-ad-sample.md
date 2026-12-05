# INDUS-AD Sample

[![Hugging Face dataset downloads in the last 30 days](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fdatasets%2Fgagandeepreehal%2Findus-ad-sample&query=%24.downloads&label=30-day%20downloads&logo=huggingface&color=yellow)](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample)

[INDUS-AD website](https://indusad.gagandeepreehal.com/) · [Sample technical guide](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html)

![Six views from a Bengaluru drive in the INDUS-AD Sample.](https://indusad.gagandeepreehal.com/assets/six-camera-poster.jpg)

*Six views from a sample recording.* [Watch the clip on the website](https://indusad.gagandeepreehal.com/#sample-video).

INDUS-AD Sample is a curated selection of **8 recordings** from the main Multicam release. It includes **55 camera MP4s**, **16 minutes 43.7 seconds** on the recording timeline, and about **9.53 GB** of video, timing, calibration, GNSS, and sampled semantic and depth annotations.

The INDUS-AD family also includes the [main Multicam release](https://huggingface.co/datasets/gagandeepreehal/indus-ad), [Monocam](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam), and the [3D LiDAR companion](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d).

## README index

- **Start here**
  - [Release breakdown](#release-breakdown)
  - [Download the sample](#download-the-sample)
  - [Overview](#overview)
  - [Key facts](#key-facts)
- **Work with the data**
  - [Four ways to work](#four-ways-to-work-with-the-sample)
  - [Dataset structure](#dataset-structure)
  - [Download one camera video](#download-one-camera-video)
  - [Dataset resources](#dataset-resources)
- **Coverage and research**
  - [Data distributions](#data-distributions)
  - [Dataset Viewer](#dataset-viewer)
  - [Sensor timing, privacy, and annotations](#sensor-timing-privacy-and-annotations)
  - [Intended uses](#intended-uses)
- **Use, cite, and contact**
  - [Limitations and responsible use](#limitations-and-responsible-use)
  - [License](#license)
  - [Citation](#citation)
  - [Authorship and maintenance](#authorship-and-maintenance)

## Release breakdown

| Release | Recordings | Recording hours | Camera MP4s | LiDAR scans | Published data |
| --- | ---: | ---: | ---: | ---: | ---: |
| [INDUS-AD](https://huggingface.co/datasets/gagandeepreehal/indus-ad) · main multi-camera | 1,469 | 85.31 h | 9,927 | — | 4.006 TB |
| [INDUS-AD Monocam](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam) · supplementary single-camera | 96 | 2.93 h | 96 | — | 36.03 GB |
| [INDUS-AD 3D](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d) · supplementary LiDAR | 8 shared | — | — | 76,052 | 29.61 GB |
| **Combined total (all three releases)** | **1,565** | **88.24 h** | **10,023** | **76,052** | **4.072 TB** |

The combined recording count and timeline count the eight shared 3D recordings once. This eight-recording sample is drawn from Multicam and is excluded from the combined total.

## Download the sample

[Request sample access on Hugging Face](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample). Once approved, sign in with `hf auth login` and download the full sample:

```bash
hf download gagandeepreehal/indus-ad-sample --repo-type dataset --local-dir indus-ad-sample
```

To get a smaller preview, use the [one-camera download example](#download-one-camera-video). The [full Multicam release](https://huggingface.co/datasets/gagandeepreehal/indus-ad) has its own access request.

## Overview

Use `recording_id` to join video, camera timing, calibration, GNSS, and sampled annotations. The sample preserves the selected Multicam recording IDs and sensor table schemas. [Selection and coverage](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html#selection-and-coverage).

## Key facts

<a id="what-is-included"></a>

| Property | Value |
| --- | ---: |
| Recordings | 8 |
| Recording timeline | 16 min 43.7 s |
| Camera MP4s | 55 |
| Camera coverage | Six surround cameras in all eight recordings; tilted-front video in seven |
| GNSS messages across both channels | 60,224 |
| Sampled camera annotations | 140 |
| Dense semantic masks / depth maps | 140 / 140 |
| Published sample size | About 9.53 GB |

## Four ways to work with the sample

- **Browse** · Preview recordings, GNSS, and annotations in the [Dataset Viewer](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/viewer).
- **Download** · Pick the [camera videos](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/tree/main/data/videos) you need or start with the [one-camera example](#download-one-camera-video).
- **Align** · Join video, calibration, and pose using the [sensor tables](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/tree/main/data/tables).
- **Analyze** · Find full-resolution semantic masks and depth maps through the [dense annotation index](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/tree/main/data/annotations/camera/dense-index).

## Dataset structure

<a id="structure-and-compatibility"></a>

![Camera video, timing and calibration, GNSS and pose, semantic labels, and depth estimates connected by recording ID.](https://indusad.gagandeepreehal.com/assets/diagrams/connected-layers.png)

Use `data/metadata.jsonl` to find video paths relative to `data/`. The [sample manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/blob/main/sample-manifest.json) lists data files and their checksums.

```text
data/
  metadata.jsonl
  videos/<camera>/<bucket>/<recording_id>.mp4
  tables/{camera-frames,calibrations,gnss,...}/
  annotations/camera/{frame-labels,dense-index,semantic,depth}/
  viewer/{videos,camera-annotations,gnss,semantic-depth}/
  manifests/
examples/quickstart.py
sample-manifest.json
```

[File layout and manifest details](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html#file-layout-and-manifests).

## Download one camera video

<a id="start-with-one-camera"></a>

After sample access is approved, install the Python dependencies and make `ffmpeg` available on your PATH. Download the files for one front-camera preview, then run the example with the local directory.

```bash
python -m pip install huggingface_hub pyarrow pillow
hf auth login
RECORDING_ID=15-04-30.906-aaa83e5e82fabb1caa4d8a3aff0bb0b7
hf download gagandeepreehal/indus-ad-sample --repo-type dataset --local-dir indus-ad-sample \
  --include examples/quickstart.py --include data/metadata.jsonl --include sample-manifest.json \
  --include data/viewer/camera-annotations/part-00000.parquet \
  --include "data/tables/gnss/*/*${RECORDING_ID}.parquet" \
  --include "data/videos/cam_front/*/${RECORDING_ID}.mp4"

python indus-ad-sample/examples/quickstart.py --local-dir indus-ad-sample
```

The example writes `sample-preview/preview.jpg`. To preview all six surround views, replace the video glob with `"data/videos/*/*/${RECORDING_ID}.mp4"` and add `--surround`. See the [preview workflow](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html#preview-workflow) for the selected inputs.

## Dataset resources

- [Sample manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/blob/main/sample-manifest.json)
- [Preview script](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/blob/main/examples/quickstart.py)
- [Sensor hardware and specifications](https://indusad.gagandeepreehal.com/docs/SENSOR_AND_TIMING_CONVENTIONS.html#sensor-hardware)
- [Multicam technical reference](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html)

## Data distributions

The charts below describe the parent releases. The sample is a curated subset. See [sample selection and coverage](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html#selection-and-coverage).

- [Recording length](https://indusad.gagandeepreehal.com/distributions.html#distribution-length)
- [Weather and visibility](https://indusad.gagandeepreehal.com/distributions.html#indus-ad-camera-conditions)
- [Traffic density](https://indusad.gagandeepreehal.com/distributions.html#indus-ad-traffic-density)
- [Obstacle types and distance](https://indusad.gagandeepreehal.com/distributions.html#obstacle-types-and-depth)
- [Roads, time of day, and vehicle motion](https://indusad.gagandeepreehal.com/distributions.html#distribution-gnss)
- [Braking and stops](https://indusad.gagandeepreehal.com/distributions.html#multicam-stop-candidates)

[All charts and methods](https://indusad.gagandeepreehal.com/distributions.html).

## Dataset Viewer

| Configuration | Row represents |
| --- | --- |
| `videos` | One recording with the available camera streams |
| `camera_annotations` | One sampled camera frame with scalar model estimates |
| `gnss` | One GNSS or pose message |
| `semantic_depth` | One sampled camera frame with a semantic and depth preview |

The Viewer’s `train` split is a publication label. [Viewer fields and source tables](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html#dataset-viewer).

## Sensor timing, privacy, and annotations

- **Timing and joins** · Use camera `rec_time_offset_ns` and the main GNSS `time_offset_ns` for alignment. [Timing and joins](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html#timing-and-joins)
- **GNSS privacy** · The sample carries the privacy-transformed GNSS tables from Multicam. [GNSS privacy](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html#gnss-privacy)
- **Camera pseudo-labels and dense archives** · The dense index identifies exact archive members for the 140 sampled frames. [Labels and dense archives](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html#camera-annotations-and-dense-archives)

## Intended uses

Use the sample to inspect the format, test a download or join, and prototype camera or pose workflows before working with the full release.

## Limitations and responsible use

<a id="limitations-licence-and-attribution"></a>

The sample is curated for inspection. Sparse annotations are model estimates. There are no steering, throttle, or brake targets. Automated blur can miss identifying details, and routes can reveal sensitive locations. Report privacy concerns privately to [indus-ad@gagandeepreehal.com](mailto:indus-ad@gagandeepreehal.com) with the repository and recording ID. [Privacy and takedown policy](https://indusad.gagandeepreehal.com/docs/DATASET_PRIVACY_AND_TAKEDOWN.html).

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit Gagandeep Reehal and INDUS-AD, and indicate changes. [Annotation notices](https://indusad.gagandeepreehal.com/docs/THIRD_PARTY_NOTICES.html).

## Citation

```bibtex
@dataset{indus_ad_sample_2026,
  author    = {Gagandeep Reehal},
  title     = {INDUS-AD Sample},
  year      = {2026},
  publisher = {Gagandeep Reehal},
  url       = {https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample}
}
```

## Authorship and maintenance

Published by **Gagandeep Reehal**. Use [repository discussions](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/discussions) for public questions or [website contact details](https://indusad.gagandeepreehal.com/#contact).
