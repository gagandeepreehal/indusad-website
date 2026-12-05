# Intrinsic Parameters

The example below is for the Sensing World SG2-AR0233C-5200-G2A-H120UA at 1920×1080. The five supplied focal-length, principal-point, and RMS values match the published values after conversion to 32-bit floating point.

| Parameter | Supplied calibration report | Published value |
| --- | ---: | ---: |
| Width (px) | — | `1920.0` |
| Height (px) | — | `1080.0` |
| FX / `focal_length_x` (px) | `1018.4665948008` | `1018.4666137695312` |
| FY / `focal_length_y` (px) | `1018.4919532912` | `1018.491943359375` |
| CX / `optical_center_x` (px) | `961.8368627164` | `961.8368530273438` |
| CY / `optical_center_y` (px) | `539.9344512289` | `539.9344482421875` |
| Skew | — | `0.0` |
| RMS / `rmse` | `0.0069` | `0.006899999920278788` |

The supplied report has `Calibration check: null`. The public rows identify camera channels. The hardware serial from the report is absent from the checked rows.

## Distortion Coefficients

The supplied report labels the entries `K1, K2, P1, P2, K3, K4, K5, K6` in that order. All eight values match `fields_json.intrinsic.distortion_coeffs` exactly in all 2,345 intrinsic rows across seven camera channels in the [example recording’s calibration table](https://huggingface.co/datasets/gagandeepreehal/indus-ad/blob/main/data/tables/calibrations/bucket=00/part-12-18-59.400-29e39d129f8745b535957b42fb1cc041.parquet). The published array does not encode a distortion-model identifier. The manufacturer’s maximum optical distortion is a separate lens specification.

```json
[
  25.8650601396,
  12.657001442,
  -7.02086e-05,
  1.94319e-05,
  0.5069227052,
  26.2723717293,
  22.7056487856,
  3.1677229543
]
```

## Resolution and geometric use

The calibration declares 1920 x 1080. The inspected recording has 1280 x 720 camera media. For the current devkit workflow, pure 1920×1080-to-1280×720 resizing is done without cropping. The adapter requires the explicit `intrinsic_image_transform: "resize"` policy and scales focal lengths, principal point and skew while retaining dimensionless distortion coefficients. See the [Devkit integration guide](https://github.com/gagandeepreehal/indus-ad-devkit/blob/main/docs/indus-ad.md).
