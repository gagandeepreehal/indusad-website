# INDUS-AD Monocam: Single-Camera Driving Dataset

<span id="indus-ad-monocam-decoded-single-camera-driving-dataset"></span>

[![Hugging Face dataset downloads in the last 30 days](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fdatasets%2Fgagandeepreehal%2Findus-ad-monocam&query=%24.downloads&label=30-day%20downloads&logo=huggingface&color=yellow)](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html)

[INDUS-AD website](https://indusad.gagandeepreehal.com/) · [Monocam technical guide](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html)

![INDUS-AD Monocam cover with original release figures and illustrative street imagery.](https://huggingface.co/datasets/gagandeepreehal/indus-ad-assets/resolve/0b23b5eae4a7031ebc2a33b3bf3ebdc7b3fbf3af/assets/monocam/monocam-hero-v1.png)

*AI-generated illustration.*

INDUS-AD Monocam is the single-camera release in the INDUS-AD dataset family. It includes **96 recordings**, **2.93 hours of indexed front-camera video**, and **105,692 camera frames**, with timing, calibration, GNSS, and sampled semantic and depth annotations. The published repository is approximately **36.03 GB**.

**The INDUS-AD package** also includes the [main multi-camera release](https://huggingface.co/datasets/gagandeepreehal/indus-ad) and the [3D LiDAR companion](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d). The three releases cover **1,565 distinct recordings and 88.24 recording hours**.

## README index

- **Start here**
  - [Release breakdown](#release-breakdown)
  - [Download a sample](#download-a-sample)
  - [Overview](#overview)
  - [Key facts](#key-facts)
- **Work with the data**
  - [Four ways to work](#four-ways-to-work-with-indus-ad-monocam)
  - [Dataset structure](#dataset-structure)
  - [Download one camera video](#download-one-camera-video)
  - [Dataset resources](#dataset-resources)
  - [Data distributions](#data-distributions)
  - [Scenario files](#scenario-files)
- **Research and data use**
  - [Sampling and splits](#sampling-and-splits)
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

The combined recording count and timeline count the eight shared 3D recordings once. The figures exclude the separately published sample.

## Download a sample

Start with [one Monocam recording](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/manifests/monocam-layout-009d166b357a1e29117a6d4c.json) and use the [download example](#download-one-camera-video) after requesting access. The separate [INDUS-AD Sample](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample) contains eight recordings from the multi-camera release.

## Overview

Use `recording_id` to connect each front-camera video with camera timing, calibration, GNSS and annotations. Sampled frames include semantic masks and estimated depth. The [Monocam technical guide](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html) documents the joins and access paths.

## Key facts

| Property | Value |
| --- | ---: |
| Recordings / front-camera MP4s | 96 / 96 |
| Indexed camera duration | 2:55:59.602 (2.93 h) |
| Camera frames | 105,692 |
| MP4 payload | 22,849,753,282 bytes |
| Approximate published repository size | 36.03 GB |
| Video format | HEVC Main 10, `hvc1`, `yuv420p10le` |
| GNSS / recorded GNSS rows | 528,492 / 105,693 |
| Sampled frame labels | 10,608 |
| Dense semantic and depth outputs | 21,216 |

## Four ways to work with INDUS-AD Monocam

<a id="ways-to-explore-indus-ad-monocam"></a>

- **Browse** · Preview recordings, pose rows, and semantic and depth outputs in the [Dataset Viewer](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/viewer).
- **Train** · Select the [front-camera MP4s](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/tree/main/data/videos/cam_front) you need, starting with the [one-video example](#download-one-camera-video).
- **Align** · Join camera timing, calibration, and pose from the [normalized sensor tables](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/tree/main/data/tables).
- **Analyze** · Locate full-resolution semantic masks and depth maps through the [dense index](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/tree/main/data/annotations/camera/dense-index).

## Dataset structure

![Illustration of camera video, timing and calibration, GNSS and pose, semantic labels, and depth estimates linked by recording_id.](https://indusad.gagandeepreehal.com/assets/diagrams/connected-layers.png)

**One recording, connected layers.** Use `recording_id` to locate the video, timing, calibration, and GNSS for the same recording. Use camera and frame keys for sampled labels and depth estimates.

```text
data/
  manifests/
    monocam-layout-<recording_id>.json
    monocam-pilot-layout.json
  viewer/
    gnss/*.parquet
    semantic-depth/*.parquet
    videos/*.parquet
  videos/
    cam_front/<bucket>/<recording_id>.mp4
  tables/
    auxiliary-messages/
    calibrations/
    camera-frames/camera=cam_front/
    camera-messages/
    gap-events/
    gnss/
    keyframes/camera=cam_front/
    recording-metadata/
    sync-groups/
  annotations/scenario/
  annotations/camera/
    frame-labels/sample_group=pilot/
    dense-index/
    depth/
    semantic/
```

Resolve video files from `video.path` in each recording manifest and other artifacts from its `files` array. The release inventory is `monocam-pilot-layout.json`. For frame joins, use recording ID, camera name, and compatible frame or time fields.

[File layout and recording manifests](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#file-layout-and-recording-manifests).

## Download one camera video

Install `huggingface_hub`, log in with an account approved for this gated dataset, and select a recording manifest:

```python
import json
from huggingface_hub import HfApi, hf_hub_download

repo_id = "gagandeepreehal/indus-ad-monocam"
revision = HfApi().repo_info(
    repo_id,
    repo_type="dataset",
    revision="main",
).sha

manifest_path = hf_hub_download(
    repo_id=repo_id,
    repo_type="dataset",
    revision=revision,
    filename="data/manifests/monocam-layout-009d166b357a1e29117a6d4c.json",
)
with open(manifest_path, encoding="utf-8") as stream:
    manifest = json.load(stream)

video_path = hf_hub_download(
    repo_id=repo_id,
    repo_type="dataset",
    revision=revision,
    filename=manifest["video"]["path"],
)
print(video_path)
```

Choose a different recording manifest to download another video.

## Dataset resources

- [Monocam schema and Viewer fields](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#viewer-columns)
- [Recording manifests](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/tree/main/data/manifests)
- [INDUS-AD devkit](https://indusad.gagandeepreehal.com/docs/devkit-quickstart.html) for the multi-camera export workflow and camera requirements
- [Dataset comparison](https://indusad.gagandeepreehal.com/#comparison)

## Data distributions

<a id="traffic-density"></a>
<a id="traffic-density-and-stop-candidates"></a>
<a id="traffic-density-and-sudden-stop-tags"></a>
<a id="obstacle-type-and-distance"></a>

- [Recording length and camera cadence](https://indusad.gagandeepreehal.com/distributions.html#monocam-recording-count)
- [Weather and visibility](https://indusad.gagandeepreehal.com/distributions.html#monocam-weather)
- [Lane markings](https://indusad.gagandeepreehal.com/distributions.html#monocam-lane-markings)
- [Time of day](https://indusad.gagandeepreehal.com/distributions.html#monocam-time-of-day)
- [Road types](https://indusad.gagandeepreehal.com/distributions.html#monocam-road-types)
- [Vehicle motion](https://indusad.gagandeepreehal.com/distributions.html#monocam-vehicle-motion)
- [Vehicle speed](https://indusad.gagandeepreehal.com/distributions.html#monocam-vehicle-speed)
- [GNSS quality](https://indusad.gagandeepreehal.com/distributions.html#monocam-gnss-quality)
- [Traffic density](https://indusad.gagandeepreehal.com/distributions.html#monocam-traffic-density)
- [Obstacle types and distance](https://indusad.gagandeepreehal.com/distributions.html#obstacle-types-and-depth)
- [Braking and stops](https://indusad.gagandeepreehal.com/distributions.html#monocam-stops)

[Monocam distribution charts](https://indusad.gagandeepreehal.com/distributions.html#monocam-distributions) · [Analysis methods](https://indusad.gagandeepreehal.com/distributions.html#monocam-analysis-method) · [Download the aggregate summary](https://indusad.gagandeepreehal.com/assets/distribution/monocam/summary.json)

## Scenario files

[Browse scenario files on Hugging Face](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/tree/main/data/annotations/scenario) · [File descriptions and join keys](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#scenario-annotation-files)

## Sampling and splits

`pilot` is a publication label. Assign recordings to partitions before selecting frames for evaluation. [Sampling and split details](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#sampling-and-splits).

## Dataset Viewer

| Configuration | Row represents | Contents |
| --- | --- | --- |
| `videos` (default) | One recording | Front-camera video, direct URL, and privacy status |
| `gnss` | One GNSS/pose message | Timing, position, motion, orientation, and quality |
| `semantic_depth` | One sampled camera frame | Semantic and depth previews, frame keys, and the estimated depth range |

The Viewer uses the technical split name `pilot`. If embedded HEVC playback is unavailable, download the MP4 via `video_url`. [Viewer column definitions](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#viewer-columns).

## Sensor timing, privacy, and annotations

<a id="camera-coverage"></a>
<a id="timing-joins-and-gnss-publication"></a>
<a id="camera-pseudo-labels-and-dense-archives"></a>
<a id="video-encoding-and-lineage"></a>

- **Timing and joins** · Use `recording_id` and the published camera and GNSS offset fields. [Timing and join keys](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#timing-and-joins)
- **GNSS privacy** · Global horizontal coordinates use a 1 m grid. Local ENU has a per-recording origin. [GNSS privacy details](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#gnss-privacy)
- **Camera pseudo-labels** · The 10,608 sampled frames have model-generated semantic, depth, weather, and image-quality labels. [Pseudo-label fields](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#camera-pseudo-labels)
- **Dense archives** · Use the dense index to find the exact TAR members for masks and depth maps. [Dense archive layout](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#dense-archives)
- **Camera and annotation coverage** · All 96 published videos use `cam_front`. Some TAR members retain the source name `cam_front_left`. [Coverage and calibration](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#camera-and-annotation-coverage)
- **Video and blur** · MP4s use HEVC Main 10 with automated face and plate blur. [Video encoding and lineage](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html#video-encoding-and-lineage)

## Intended uses

Use Monocam for non-commercial monocular perception, video and world models, pose alignment, localization, or data tooling.

## Limitations and responsible use

Automated blur can miss identifying details, and trajectories can reveal routes. Do not re-identify or track people or expose sensitive locations. Send private reports to [indus-ad@gagandeepreehal.com](mailto:indus-ad@gagandeepreehal.com) with the repository and recording ID or file path.

## License

Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit the source and indicate changes. Commercial use is prohibited.

## Citation

```bibtex
@dataset{indus_ad_monocam_2026,
  author    = {Gagandeep Reehal},
  title     = {INDUS-AD Monocam: Decoded Single-Camera Driving Dataset},
  year      = {2026},
  publisher = {Gagandeep Reehal},
  url       = {https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam}
}
```

## Authorship and maintenance

Published by **Gagandeep Reehal**. Use [repository discussions](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/discussions) for public questions.

[Website contact details](https://indusad.gagandeepreehal.com/#contact).
