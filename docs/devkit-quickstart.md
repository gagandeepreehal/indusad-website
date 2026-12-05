# INDUS-AD devkit quickstart

## Install and build

Use Python 3.12 on Linux or macOS. Request [INDUS-AD access on Hugging Face](https://huggingface.co/datasets/gagandeepreehal/indus-ad) before running the example.

Allow about 209 MB for downloads and 2 GiB of working space, plus the Python environment. The example skips dense semantic and depth archives.

The example follows the current Multicam release. The build resolves the Hugging Face commit once and records it in the export.

Check out [Devkit v1.0.0](https://github.com/gagandeepreehal/indus-ad-devkit/releases/tag/v1.0.0) and run the example:

```bash
git clone --branch v1.0.0 https://github.com/gagandeepreehal/indus-ad-devkit.git
cd indus-ad-devkit
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
hf auth login
cp examples/indus_ad_v21_config.json dataset_config.json
cp examples/indus_ad_annotations.jsonl annotations.jsonl
indus-ad build --config dataset_config.json
indus-ad validate --dataroot var/indus-ad-datasets/v1.0-trainval --version v1.0-trainval
indus-ad inspect --dataroot var/indus-ad-datasets/v1.0-trainval --version v1.0-trainval
```

The previously verified run exported 1 scene, 48 samples, and 288 camera images, with 2 joined pseudo-label rows and 4 dense references.

Use `indus-ad` for new commands. Existing scripts can still use `dataset-devkit`.

The official nuScenes loader requires NumPy <2.

## Choose a release

Use the [Sample configuration changes](https://github.com/gagandeepreehal/indus-ad-devkit/blob/v1.0.0/docs/indus-ad.md#build-from-sample) to try the camera and GNSS export with a smaller release. For a front-camera-only export, set both camera lists in the configuration to `["cam_front"]`.

Use [the native file workflow](https://github.com/gagandeepreehal/indus-ad-devkit/tree/v1.0.0#native-monocam-and-lidar-files) to plan or verify Monocam downloads and LiDAR scan indexes, calibration, and archives by recording ID.

## Historical bounded build measurement

The earlier macOS run used recording `17-58-38.892-1cafd700d18c4a09a1f9db053c7933c1`. The example selects one scene with a catch-all rule and quota 1.

## Selection and transfer size

| Artifact class | Bytes |
| --- | ---: |
| Six camera videos | 190,924,636 |
| Camera-frame, calibration and GNSS tables | 499,082 |
| Shared controls, including annotation and dense indexes | 17,240,772 |
| Total | 208,664,490 |

Allow about 209 MB for downloads and 2 GiB of working space, plus the Python environment. Dense TAR payloads are disabled in the example.

## Measured result

| Metric | Result |
| --- | --- |
| Output | 1 scene, 48 samples, 288 images |
| Joined annotations | 2 pseudo-label rows and 4 dense references |
| Build runtime | 59.7 seconds with source files cached |
| Checks | CLI validate, inspect and official nuScenes load passed |

See the [acceptance receipt](https://github.com/gagandeepreehal/indus-ad-devkit/blob/d830a6d8166913e6477f102260d895c78014b403/docs/quickstart-acceptance.json) for the exact run. To change the selection, set the recording IDs and scenario quotas. An empty recording list includes every source match. An empty scenario-rules list selects no scenes.

## Python support and mandatory format check

Devkit v1.0.0 requires Python 3.12. The official nuScenes loader requires NumPy below 2 and checks the output before publication.

## Current integrated timing and trimming policy

See [camera and GNSS timing](https://indusad.gagandeepreehal.com/docs/DEVKIT_TIMING_POLICY.html) for the current clocks and gap rules.
