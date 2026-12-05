# INDUS-AD documentation

## Data distributions

[Distribution charts and methods](https://indusad.gagandeepreehal.com/distributions.html)

---

# INDUS-AD: Indian Dataset of Unstructured Urban Scenes for Autonomous Driving

[![Hugging Face dataset downloads in the last 30 days](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fdatasets%2Fgagandeepreehal%2Findus-ad&query=%24.downloads&label=30-day%20downloads&logo=huggingface&color=yellow)](https://huggingface.co/datasets/gagandeepreehal/indus-ad)

![INDUS-AD overview graphic combining Bengaluru surround-camera imagery with current dataset scale: 1,469 recordings, 9,927 MP4s, 4.006 TB, and 85.31 recording-timeline hours.](https://huggingface.co/datasets/gagandeepreehal/indus-ad-assets/resolve/main/assets/indus-ad-hero-v3.png)

INDUS-AD is the largest publicly available Indian autonomous driving datasets, contains 1,469 driving recordings from Bengaluru, India, spanning 85.31 recording hours. The 4.006 TB release includes 9,927 MP4s with face and plate blur, 588.57 hours summed across camera views, GNSS and calibration tables, and model-generated semantic and depth annotations.

**The INDUS-AD package** includes the main multi-camera release for surround video, GNSS, timing, and calibration. [INDUS-AD Monocam](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam) contains single-camera drives, and [INDUS-AD 3D](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d) adds LiDAR scans from eight recordings shared with the main release. Together, the three releases cover **1,565 distinct recordings and 88.24 recording hours**. An [eight-recording sample](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample) is available separately.

<span id="table-of-contents"></span>

## README index

[View the Hugging Face README](https://huggingface.co/datasets/gagandeepreehal/indus-ad#readme-index).

- **Start here**
  - [Release breakdown](https://indusad.gagandeepreehal.com/docs/indus-ad.html#release-breakdown)
  - [Download the sample](https://indusad.gagandeepreehal.com/docs/indus-ad.html#download-the-sample)
  - [Overview](https://indusad.gagandeepreehal.com/docs/indus-ad.html#overview)
  - [Key facts](https://indusad.gagandeepreehal.com/docs/indus-ad.html#key-facts)
  - [Dataset comparison](https://indusad.gagandeepreehal.com/docs/indus-ad.html#comparison-with-major-public-driving-datasets)
- **Work with the data**
  - [Four ways to work](https://indusad.gagandeepreehal.com/docs/indus-ad.html#four-ways-to-work-with-indus-ad)
  - [Dataset structure](https://indusad.gagandeepreehal.com/docs/indus-ad.html#dataset-structure)
  - [Download one camera video](https://indusad.gagandeepreehal.com/docs/indus-ad.html#download-one-camera-video)
  - [Dataset resources](https://indusad.gagandeepreehal.com/docs/indus-ad.html#dataset-resources)
  - [Data distributions](https://indusad.gagandeepreehal.com/docs/indus-ad.html#data-distributions)
  - [Scenario files](https://indusad.gagandeepreehal.com/docs/indus-ad.html#scenario-files)
- **Sensors and coverage**
  - [Sensor hardware and specifications](https://indusad.gagandeepreehal.com/docs/SENSOR_AND_TIMING_CONVENTIONS.html#sensor-hardware)
  - [Sensor mounting geometry](https://indusad.gagandeepreehal.com/docs/indus-ad.html#sensor-mounting-geometry)
  - [Bengaluru coverage](https://indusad.gagandeepreehal.com/docs/indus-ad.html#bengaluru-coverage)
  - [Driving-condition examples](https://indusad.gagandeepreehal.com/docs/indus-ad.html#driving-condition-examples)
- **Research and data use**
  - [Researcher-controlled data policy](https://indusad.gagandeepreehal.com/docs/indus-ad.html#researcher-controlled-data-policy)
  - [Dataset Viewer](https://indusad.gagandeepreehal.com/docs/indus-ad.html#dataset-viewer)
  - [Timing, privacy, labels, and coverage](https://indusad.gagandeepreehal.com/docs/indus-ad.html#sensor-timing-privacy-and-annotations)
  - [Intended uses](https://indusad.gagandeepreehal.com/docs/indus-ad.html#intended-uses)
- **Use, cite, and contact**
  - [Limitations and responsible use](https://indusad.gagandeepreehal.com/docs/indus-ad.html#limitations-and-responsible-use)
  - [License](https://indusad.gagandeepreehal.com/docs/indus-ad.html#license)
  - [Citation](https://indusad.gagandeepreehal.com/docs/indus-ad.html#citation)
  - [Authorship and maintenance](https://indusad.gagandeepreehal.com/docs/indus-ad.html#authorship-and-maintenance)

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

---

# INDUS-AD Monocam: Single-Camera Driving Dataset

[![Hugging Face dataset downloads in the last 30 days](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fdatasets%2Fgagandeepreehal%2Findus-ad-monocam&query=%24.downloads&label=30-day%20downloads&logo=huggingface&color=yellow)](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html)

[INDUS-AD website](https://indusad.gagandeepreehal.com/) · [Monocam technical guide](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html)

![INDUS-AD Monocam cover with original release figures and illustrative street imagery.](https://huggingface.co/datasets/gagandeepreehal/indus-ad-assets/resolve/0b23b5eae4a7031ebc2a33b3bf3ebdc7b3fbf3af/assets/monocam/monocam-hero-v1.png)

*AI-generated illustration.*

INDUS-AD Monocam is the single-camera release in the INDUS-AD dataset family. It includes **96 recordings**, **2.93 hours of indexed front-camera video**, and **105,692 camera frames**, with timing, calibration, GNSS, and sampled semantic and depth annotations. The published repository is approximately **36.03 GB**.

**The INDUS-AD package** also includes the [main multi-camera release](https://huggingface.co/datasets/gagandeepreehal/indus-ad) and the [3D LiDAR companion](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d). The three releases cover **1,565 distinct recordings and 88.24 recording hours**.

## README index

- **Start here**
  - [Release breakdown](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#release-breakdown)
  - [Download a sample](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#download-a-sample)
  - [Overview](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#overview)
  - [Key facts](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#key-facts)
- **Work with the data**
  - [Four ways to work](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#four-ways-to-work-with-indus-ad-monocam)
  - [Dataset structure](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#dataset-structure)
  - [Download one camera video](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#download-one-camera-video)
  - [Dataset resources](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#dataset-resources)
  - [Data distributions](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#data-distributions)
  - [Scenario files](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#scenario-files)
- **Research and data use**
  - [Sampling and splits](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#sampling-and-splits)
  - [Dataset Viewer](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#dataset-viewer)
  - [Sensor timing, privacy, and annotations](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#sensor-timing-privacy-and-annotations)
  - [Intended uses](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#intended-uses)
- **Use, cite, and contact**
  - [Limitations and responsible use](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#limitations-and-responsible-use)
  - [License](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#license)
  - [Citation](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#citation)
  - [Authorship and maintenance](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#authorship-and-maintenance)

## Release breakdown

| Release | Recordings | Recording hours | Camera MP4s | LiDAR scans | Published data |
| --- | ---: | ---: | ---: | ---: | ---: |
| [INDUS-AD](https://huggingface.co/datasets/gagandeepreehal/indus-ad) · main multi-camera | 1,469 | 85.31 h | 9,927 | — | 4.006 TB |
| [INDUS-AD Monocam](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam) · supplementary single-camera | 96 | 2.93 h | 96 | — | 36.03 GB |
| [INDUS-AD 3D](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d) · supplementary LiDAR | 8 shared | — | — | 76,052 | 29.61 GB |
| **Combined total (all three releases)** | **1,565** | **88.24 h** | **10,023** | **76,052** | **4.072 TB** |

The combined recording count and timeline count the eight shared 3D recordings once. The figures exclude the separately published sample.

## Download a sample

Start with [one Monocam recording](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/blob/main/data/manifests/monocam-layout-009d166b357a1e29117a6d4c.json) and use the [download example](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#download-one-camera-video) after requesting access. The separate [INDUS-AD Sample](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample) contains eight recordings from the multi-camera release.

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
- **Train** · Select the [front-camera MP4s](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam/tree/main/data/videos/cam_front) you need, starting with the [one-video example](https://indusad.gagandeepreehal.com/docs/indus-ad-monocam.html#download-one-camera-video).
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

---

# INDUS-AD Sample

[![Hugging Face dataset downloads in the last 30 days](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fdatasets%2Fgagandeepreehal%2Findus-ad-sample&query=%24.downloads&label=30-day%20downloads&logo=huggingface&color=yellow)](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample)

[INDUS-AD website](https://indusad.gagandeepreehal.com/) · [Sample technical guide](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html)

![Six views from a Bengaluru drive in the INDUS-AD Sample.](https://indusad.gagandeepreehal.com/assets/six-camera-poster.jpg)

*Six views from a sample recording.* [Watch the clip on the website](https://indusad.gagandeepreehal.com/#sample-video).

INDUS-AD Sample is a curated selection of **8 recordings** from the main Multicam release. It includes **55 camera MP4s**, **16 minutes 43.7 seconds** on the recording timeline, and about **9.53 GB** of video, timing, calibration, GNSS, and sampled semantic and depth annotations.

The INDUS-AD family also includes the [main Multicam release](https://huggingface.co/datasets/gagandeepreehal/indus-ad), [Monocam](https://huggingface.co/datasets/gagandeepreehal/indus-ad-monocam), and the [3D LiDAR companion](https://huggingface.co/datasets/gagandeepreehal/indus-ad-3d).

## README index

- **Start here**
  - [Release breakdown](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#release-breakdown)
  - [Download the sample](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#download-the-sample)
  - [Overview](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#overview)
  - [Key facts](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#key-facts)
- **Work with the data**
  - [Four ways to work](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#four-ways-to-work-with-the-sample)
  - [Dataset structure](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#dataset-structure)
  - [Download one camera video](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#download-one-camera-video)
  - [Dataset resources](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#dataset-resources)
- **Coverage and research**
  - [Data distributions](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#data-distributions)
  - [Dataset Viewer](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#dataset-viewer)
  - [Sensor timing, privacy, and annotations](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#sensor-timing-privacy-and-annotations)
  - [Intended uses](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#intended-uses)
- **Use, cite, and contact**
  - [Limitations and responsible use](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#limitations-and-responsible-use)
  - [License](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#license)
  - [Citation](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#citation)
  - [Authorship and maintenance](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#authorship-and-maintenance)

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

To get a smaller preview, use the [one-camera download example](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#download-one-camera-video). The [full Multicam release](https://huggingface.co/datasets/gagandeepreehal/indus-ad) has its own access request.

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
- **Download** · Pick the [camera videos](https://huggingface.co/datasets/gagandeepreehal/indus-ad-sample/tree/main/data/videos) you need or start with the [one-camera example](https://indusad.gagandeepreehal.com/docs/indus-ad-sample.html#download-one-camera-video).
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

---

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

Scans pair compressed point data with JSON sidecars. The Ouster OS-1-128 uses the `RNG19_RFL8_SIG16_NIR16` single-return profile. Calibration tables include beam angles and sensor transforms. The internal IMU configuration is available in metadata.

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

## Technical reference

- [Dataset schema](https://indusad.gagandeepreehal.com/docs/DATASET_SCHEMA.html)
- [Monocam dataset schema](https://indusad.gagandeepreehal.com/docs/MONOCAM_DATASET_SCHEMA.html)
- [Sample dataset schema](https://indusad.gagandeepreehal.com/docs/SAMPLE_DATASET_SCHEMA.html)
- [3D dataset schema](https://indusad.gagandeepreehal.com/docs/LIDAR_DATASET_SCHEMA.html)
- [Column dictionary](https://indusad.gagandeepreehal.com/docs/TABLE_COLUMN_DICTIONARY.html)
- [Sensor and timing conventions](https://indusad.gagandeepreehal.com/docs/SENSOR_AND_TIMING_CONVENTIONS.html)
- [Sensor mounting geometry](https://indusad.gagandeepreehal.com/docs/SENSOR_MOUNTING_GEOMETRY.html)
- [Camera intrinsics](https://indusad.gagandeepreehal.com/docs/CAMERA_INTRINSICS.html)
- [Camera extrinsics](https://indusad.gagandeepreehal.com/docs/CAMERA_EXTRINSICS.html)
- [Third-party notices](https://indusad.gagandeepreehal.com/docs/THIRD_PARTY_NOTICES.html)
- [Privacy and takedown](https://indusad.gagandeepreehal.com/docs/DATASET_PRIVACY_AND_TAKEDOWN.html)

## Devkit

- [Quickstart](https://indusad.gagandeepreehal.com/docs/devkit-quickstart.html)
- [Troubleshooting](https://indusad.gagandeepreehal.com/docs/devkit-troubleshooting.html)
- [Annotation coverage and exact joins](https://indusad.gagandeepreehal.com/docs/devkit-annotation-coverage.html)
- [Timing and trimming policy](https://indusad.gagandeepreehal.com/docs/DEVKIT_TIMING_POLICY.html)
