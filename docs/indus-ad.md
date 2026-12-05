# INDUS-AD: Indian Dataset of Unstructured Urban Scenes for Autonomous Driving

[![Hugging Face dataset downloads in the last 30 days](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fdatasets%2Fgagandeepreehal%2Findus-ad&query=%24.downloads&label=30-day%20downloads&logo=huggingface&color=yellow)](https://huggingface.co/datasets/gagandeepreehal/indus-ad)

![INDUS-AD overview graphic combining Bengaluru surround-camera imagery with current dataset scale: 1,469 recordings, 9,927 MP4s, 4.006 TB, and 85.31 recording-timeline hours.](https://huggingface.co/datasets/gagandeepreehal/indus-ad-assets/resolve/main/assets/indus-ad-hero-v3.png)

INDUS-AD is the largest publicly available Indian autonomous driving datasets, contains 1,469 driving recordings from Bengaluru, India, spanning 85.31 recording hours. The 4.006 TB release includes 9,927 MP4s with face and plate blur, 588.57 hours summed across camera views, GNSS and calibration tables, and model-generated semantic and depth annotations.

**The INDUS-AD package** includes the main multi-camera release for surround video, GNSS, timing, and calibration. [INDUS-AD Monocam](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam) contains single-camera drives, and [INDUS-AD 3D](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d) adds LiDAR scans from eight recordings shared with the main release. Together, the three releases cover **1,565 distinct recordings and 88.24 recording hours**. An [eight-recording sample](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample) is available separately.

<span id="table-of-contents"></span>

## README index

[View the Hugging Face README](https://huggingface.co/datasets/gagandeepreehal/indus-ad#readme-index).

- **Start here**
  - [Release breakdown](#release-breakdown)
  - [Download the sample](#download-the-sample)
  - [Overview](#overview)
  - [Key facts](#key-facts)
  - [Dataset comparison](#comparison-with-major-public-driving-datasets)
- **Work with the data**
  - [Four ways to work](#four-ways-to-work-with-indus-ad)
  - [Dataset structure](#dataset-structure)
  - [Download one camera video](#download-one-camera-video)
  - [Dataset resources](#dataset-resources)
  - [Data distributions](#data-distributions)
  - [Scenario files](#scenario-files)
- **Sensors and coverage**
  - [Sensor hardware and specifications](https://indusad.gagandeepreehal.com/docs/SENSOR_AND_TIMING_CONVENTIONS.html#sensor-hardware)
  - [Sensor mounting geometry](#sensor-mounting-geometry)
  - [Bengaluru coverage](#bengaluru-coverage)
  - [Driving-condition examples](#driving-condition-examples)
- **Research and data use**
  - [Researcher-controlled data policy](#researcher-controlled-data-policy)
  - [Dataset Viewer](#dataset-viewer)
  - [Timing, privacy, labels, and coverage](#sensor-timing-privacy-and-annotations)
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

The combined recording count and timeline count the eight shared 3D recordings once. The sample and raw archives are excluded.

<a id="download-the-sample"></a>

[Download the public sample](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample) for eight recordings, 55 camera videos, and matching GNSS, calibration, and sampled annotations (about 9.53 GB).

[Website release guides](https://indusad.gagandeepreehal.com/docs/).

## Overview

Use `recording_id` to join video, camera timing, calibration, GNSS, and annotations.

The [INDUS-AD devkit](https://github.com/gagandeepreehal/indus-ad-devkit) exports selected recordings to nuScenes format. The [six-camera quickstart](https://indusad.gagandeepreehal.com/docs/devkit-quickstart.html) uses one recording (about 209 MB) and exports 48 samples and 288 images. See the [validation results](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/collateral/devkit-quickstart-acceptance.json).

![Six front and rear camera views from the Bengaluru sample recording.](https://indusad.gagandeepreehal.com/assets/six-camera-poster.jpg)

*Six-camera surround view from Bengaluru.*

Recorded edge cases include two-wheelers filtering between auto-rickshaws near a bus on wet pavement at dusk, successive merges through barrier-lined work zones, and oncoming riders passing queues on streets narrowed by parked vehicles. Linked surround views and GNSS let researchers examine when an actor comes into view and how the recording vehicle moves during the interaction. These Bengaluru recordings complement global driving benchmarks with examples for evaluating perception and motion prediction in dense, mixed traffic.

## Key facts

| Property | Value |
| --- | ---: |
| Recordings / video Viewer rows | 1,469 |
| Camera MP4 files | 9,927 |
| MP4 payload bytes | 3,956,842,789,114 |
| Approximate published repository size | 4.006 TB |
| Recording timeline (longest camera stream per recording) | 85:18:25.609 (85.31 hours) |
| Aggregate camera-view duration | 588:34:01.225 (588.57 hours) |
| Face/plate-blurred MP4 files | 9,927 |
| Named camera positions | 7 |
| GNSS recording tables | 1,469 |
| Camera-frame tables | 9,927 |
| Frame-label tables | 1,469 |
| Camera-annotation Viewer rows | 34,306 |
| Semantic/depth Viewer rows | 34,306 |
| GNSS Viewer rows | 18,373,026 |
| Dense-index tables | 69 |
| Dense depth archives | 68 |
| Dense semantic archives | 1 |
| Authored benchmark split | None |

[Dataset schema and coverage tables](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html).

## Comparison with major public driving datasets

INDUS-AD is the largest Indian autonomous driving dataset by released recording duration among the Indian datasets compared. [See the full comparison on the INDUS-AD website](https://indusad.gagandeepreehal.com/#comparison).

## Four ways to work with INDUS-AD

![Four ways to work with INDUS-AD: browse the Dataset Viewer, download camera MP4s, read sensor tables, or retrieve dense annotations.](https://indusad.gagandeepreehal.com/assets/diagrams/homepage-access-paths.webp?v=theme-spacing)

- **Browse** · Preview videos, sampled annotations, GNSS, and semantic and depth outputs in the [Dataset Viewer](https://huggingface.co/datasets/gagandeepreehal/indus-ad/viewer).
- **Train** · Choose the [camera MP4s](https://huggingface.co/datasets/gagandeepreehal/indus-ad/tree/main/data/videos) you need. Start with the [one-camera download example](#download-one-camera-video).
- **Align** · Join camera timing, pose, and calibration from the [normalized tables](https://huggingface.co/datasets/gagandeepreehal/indus-ad/tree/main/data/tables). Use `recording_id` to match recordings across layers.
- **Analyze** · Locate full-resolution semantic masks and depth maps through the [dense annotation index](https://huggingface.co/datasets/gagandeepreehal/indus-ad/tree/main/data/annotations/camera/dense-index).

[Getting started guide](https://indusad.gagandeepreehal.com/#get-started).

## Dataset structure

![Illustration of camera video, timing and calibration, GNSS and pose, semantic labels, and depth estimates linked by recording_id.](https://indusad.gagandeepreehal.com/assets/diagrams/connected-layers.png)

**One recording, connected layers.** Use `recording_id` to locate the video, timing, calibration, and GNSS for the same recording. Use camera and frame keys for sampled labels and depth estimates.

```text
data/
  metadata.jsonl
  manifests/
    video-integrity.jsonl
    video-privacy-release.json
    quality-summary/
      camera_duration_summary.csv
      quality_summary_manifest.json
  viewer/
    camera-annotations/*.parquet
    gnss/*.parquet
    semantic-depth/*.parquet
    videos/*.parquet
  videos/
    <camera>/<two-hex-bucket>/<recording_id>.mp4
  tables/
    auxiliary-messages/
    calibrations/
    camera-frames/
    camera-messages/
    gap-events/
    gnss/
    keyframes/
    recording-metadata/
    recording-quality-summary/
    sync-groups/
  annotations/scenario/
  annotations/camera/
    frame-labels/sample_group=<group>/
    dense-index/
    depth/
    semantic/
```

The date-free `recording_id` is the stable join key across video, GNSS, camera timing, frame labels, and dense archive indexes. The two-character video bucket is `sha256(recording_id)[:2]`; it is only a deterministic storage partition. Use `data/metadata.jsonl` rather than guessing paths.

Annotation folders use `sample_group=train`, `sample_group=validation`, and `sample_group=test`. These and the legacy `split` column are sampling groups, not benchmark partitions. See the [path migration map](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/collateral/sample-group-path-migration.json).

[Schema and source-table references](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#source-tables).

## Download one camera video

```python
import json
from huggingface_hub import HfApi, hf_hub_download

repo_id = "gagandeepreehal/indus-ad"
revision = HfApi().repo_info(
    repo_id,
    repo_type="dataset",
    revision="main",
).sha
recording_id = "17-53-27.393-d655e06f8e7ee863e68443502137f2fe"

metadata_path = hf_hub_download(
    repo_id=repo_id,
    repo_type="dataset",
    revision=revision,
    filename="data/metadata.jsonl",
)

with open(metadata_path, encoding="utf-8") as stream:
    rows = (json.loads(line) for line in stream)
    row = next(row for row in rows if row["recording_id"] == recording_id)

relative_path = row["cam_front_video_file_name"]
video_path = hf_hub_download(
    repo_id=repo_id,
    repo_type="dataset",
    revision=revision,
    filename=f"data/{relative_path}",
)
print(video_path)
```

The example requires accepted gated access and a logged-in Hugging Face account. It resolves `main` once, then uses that immutable commit for both downloads. Replace `recording_id` with any value from `data/metadata.jsonl`. Download narrow file patterns rather than cloning the complete multi-terabyte repository.

[Website devkit quickstart](https://indusad.gagandeepreehal.com/docs/devkit-quickstart.html).

## Dataset resources

The following supporting resources are packaged with this dataset:

- [camera-duration evidence](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/manifests/quality-summary/camera_duration_summary.csv);
- [recording-level quality summary](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/tables/recording-quality-summary/recording_quality_summary.parquet) and its [canonical integrity manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/manifests/quality-summary/quality_summary_manifest.json);
- [sensor and timing conventions](https://indusad.gagandeepreehal.com/docs/SENSOR_AND_TIMING_CONVENTIONS.html), [dataset schema and annotation coverage](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html), and [source-table column dictionary](https://indusad.gagandeepreehal.com/docs/TABLE_COLUMN_DICTIONARY.html);
- [privacy and recording-level takedown policy](https://indusad.gagandeepreehal.com/docs/DATASET_PRIVACY_AND_TAKEDOWN.html).

## Data distributions

<a id="traffic-density-and-stop-candidates"></a>
<a id="traffic-density-and-sudden-stop-tags"></a>
<a id="obstacle-type-and-distance"></a>

- [Recording length](https://indusad.gagandeepreehal.com/distributions.html#distribution-length)
- [Weather and visibility](https://indusad.gagandeepreehal.com/distributions.html#indus-ad-camera-conditions)
- [Traffic density](https://indusad.gagandeepreehal.com/distributions.html#indus-ad-traffic-density)
- [Obstacle types and distance](https://indusad.gagandeepreehal.com/distributions.html#obstacle-types-and-depth)
- [Roads, time of day, and vehicle motion](https://indusad.gagandeepreehal.com/distributions.html#distribution-gnss)
- [Braking and stops](https://indusad.gagandeepreehal.com/distributions.html#multicam-stop-candidates)

[Homepage overview](https://indusad.gagandeepreehal.com/#data-distributions) · [All charts](https://indusad.gagandeepreehal.com/distributions.html) · [Analysis methods](https://indusad.gagandeepreehal.com/distributions.html#distribution-methodology) · [Monocam distributions](https://indusad.gagandeepreehal.com/distributions.html#monocam-distributions)

## Scenario files

The [scenario annotations](https://huggingface.co/datasets/gagandeepreehal/indus-ad/tree/main/data/annotations/scenario) contain traffic density and obstacle coverage for sampled frames, plus GNSS-derived braking and sudden-stop candidates.

| Table | Contents |
| --- | --- |
| [traffic_density.parquet](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/traffic_density.parquet) | Obstacle-pixel fractions by group, total coverage, and density tag per sampled frame |
| [stops.parquet](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/stops.parquet) | Braking-to-stop candidates with a flag for the sudden-stop subset |
| [sudden_stops.parquet](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/sudden_stops.parquet) | Sudden-stop candidates with evidence from the two-second approach window |
| [recording_coverage.parquet](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/recording_coverage.parquet) | Per-recording camera-label counts, usable GNSS speed duration, and separate event counts |
| [Traffic and stops manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/traffic_and_stops_manifest.json) | Rule parameters, input revision, aggregate counts, and file hashes |

Join camera rows to the sampled frame labels by `recording_id`, `camera_name`, and `frame_id`. Join stop candidates and coverage by `recording_id`. Event time is in the normalized GNSS payload offset namespace.

[Per-frame obstacle coverage](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/obstacle_coverage.parquet) · [By obstacle type](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/obstacle_type.csv) · [By estimated distance](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/obstacle_distance.csv) · [By type and distance](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/obstacle_type_and_distance.csv) · [Obstacle coverage manifest](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/annotations/scenario/obstacle_coverage_manifest.json)

[Scenario annotation schema](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#scenario-annotation-tables).

## Sensor mounting geometry

The rig uses Sensing World H120UA cameras, a Trimble BX992 with two LV59 antennas and RTK corrections, and an Ouster OS1-128 Rev7 LiDAR. See the [sensor specifications and camera–GNSS timing](https://indusad.gagandeepreehal.com/docs/SENSOR_AND_TIMING_CONVENTIONS.html#sensor-hardware).

![Illustrative vehicle layout showing seven camera positions and an Ouster OS1-128 LiDAR.](https://indusad.gagandeepreehal.com/assets/diagrams/sensor-layout.png)

The diagram shows the seven-camera rig and LiDAR mount. It uses a rear-right yaw of +118.5°, while the calibrated overlay uses +117.5°. LiDAR scans are available in [INDUS-AD 3D](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d).

The [mounting reference](https://indusad.gagandeepreehal.com/docs/SENSOR_MOUNTING_GEOMETRY.html) and [JSON](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/collateral/sensor_mounting_geometry.json) list camera positions, rig IMU and LiDAR offsets, ground heights, and Rx/Rz rotations. Positions use metres relative to `cam_front`, with Y forward, Z up, and positive X on the left. Use the recorded calibration tables for optical-frame projection.

## Bengaluru coverage

![Static route-density map of Bengaluru and surrounding road corridors.](https://indusad.gagandeepreehal.com/assets/coverage-map/overview.png)

The recordings span Bengaluru (Bangalore). Brighter map areas show greater recording concentration.

[Website coverage map](https://indusad.gagandeepreehal.com/#coverage).

## Driving-condition examples

![Four recorded road examples showing clear, overcast, wet-road, and low-light scenes.](https://indusad.gagandeepreehal.com/assets/driving-conditions.png)

Selected frames illustrate clear, overcast, wet-road, and low-light conditions. Condition labels are machine-generated.

[Weather and visibility method](https://indusad.gagandeepreehal.com/distributions.html#weather-method).

## Researcher-controlled data policy

![Research workflow linking the published data, frame selection, timing and split policies, and a reproducible export.](https://indusad.gagandeepreehal.com/assets/diagrams/homepage-research-workflow.webp?v=theme-spacing)

Select the published layers and define the sampling, synchronization, and partition policy for your research task.

[Devkit timing and trimming policy](https://indusad.gagandeepreehal.com/docs/DEVKIT_TIMING_POLICY.html).

## Dataset Viewer

The Viewer has four separate configurations so rows with different meanings are never flattened into one table:

- `videos` (default): one row per recording with `recording_id` and seven camera video columns;
- `camera_annotations`: one row per sampled camera frame with semantic, depth, weather, and image-quality pseudo-label fields;
- `gnss`: one row per GNSS message with timing, privacy-transformed coordinates, motion, orientation, validity, and RTK/accuracy fields;
- `semantic_depth`: one row per sampled camera frame with a colorized semantic-mask preview, a colorized metric-depth preview, exact join keys, and the per-frame depth range in meters.

Video checksums are available in `data/manifests/video-integrity.jsonl`.

Missing tilted-camera values remain null. Video paths in `data/metadata.jsonl` are relative to `data/`.

The Viewer’s technical `train` label is retained for API compatibility; researchers define their evaluation partitions.

[Viewer column definitions](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#viewer-columns).

## Sensor timing, privacy, and annotations

<a id="camera-coverage"></a>
<a id="timing-joins-and-gnss-privacy-transformation"></a>
<a id="camera-pseudo-labels-and-dense-archives"></a>
<a id="annotation-coverage-and-interpretation"></a>

- **Timing and joins** · Join by recording ID, then use the published camera and GNSS timestamps for alignment. [Technical details](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#timing-and-joins).
- **GNSS privacy** · Global horizontal positions are published at about 1 m resolution. Local ENU and height are retained. [Technical details](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#gnss-privacy).
- **Camera pseudo-labels** · Sampled frames include model-generated semantic, depth, weather, and image-quality labels. [Technical details](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#camera-pseudo-labels).
- **Dense archives** · Find full-resolution semantic masks and depth maps through the dense index. [Technical details](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#dense-archives).
- **Camera and annotation coverage** · Six surround cameras cover all 1,469 recordings. Sampled labels cover 3,169 video streams. [Technical details](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html#camera-and-annotation-coverage).

## Intended uses

Appropriate non-commercial uses include end-to-end trajectory research with carefully derived pose-based future-motion targets; video foundation models and world models; camera perception and representation learning; temporal and cross-camera synchronization; GNSS/pose alignment; localization experiments; calibration; data-quality tooling; teaching; and research demonstrations.

[Explore the research use cases on the website](https://indusad.gagandeepreehal.com/#research).

## Limitations and responsible use

Sensor coverage varies by recording. Automated blur can miss faces or plates, and trajectories can reveal routes. The release is intended for research.

Do not use the data to re-identify or track individuals or expose sensitive locations.

For a privacy or takedown report, email [indus-ad@gagandeepreehal.com](mailto:indus-ad@gagandeepreehal.com) with the subject `Dataset privacy or takedown request`. Include the dataset name and the `recording_id` or file path, if available.

[Privacy and takedown policy](https://indusad.gagandeepreehal.com/docs/DATASET_PRIVACY_AND_TAKEDOWN.html).

## License

Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit the source and indicate changes. Commercial use is prohibited.

[Website licensing information](https://indusad.gagandeepreehal.com/#licensing).

## Citation

```bibtex
@dataset{indus_ad_2026,
  author    = {Gagandeep Reehal},
  title     = {INDUS-AD: Indian Dataset of Unstructured Urban Scenes for Autonomous Driving},
  year      = {2026},
  publisher = {Gagandeep Reehal},
  url       = {https://huggingface.co/datasets/gagandeepreehal/indus-ad}
}
```

[Website citations and BibTeX](https://indusad.gagandeepreehal.com/#citation).

## Authorship and maintenance

**Author and publisher: Gagandeep Reehal.**

Use the [repository discussions](https://huggingface.co/datasets/gagandeepreehal/indus-ad/discussions) for non-sensitive questions and corrections. Use the private contact route above for privacy and takedown reports.

[Website contact details](https://indusad.gagandeepreehal.com/#contact).
