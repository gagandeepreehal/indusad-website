# Camera and GNSS timing and trimming

The devkit uses camera payload `rec_timestamp` for frame selection, synchronization, exported camera times, and ego-pose queries. For GNSS, it uses the main `gnss` channel's payload `timestamp`.

| Input | Published offset |
| --- | --- |
| Camera payload `rec_timestamp` | `rec_time_offset_ns` |
| Main `gnss` payload `timestamp` | `time_offset_ns` |

Both offsets use the same recording anchor. They retain the original clock differences. Camera payload `timestamp` is a separate batch field and can be zero even when `rec_timestamp` is populated. Within each source channel and message index, camera messages must agree on the recorded timestamp. Keep `rec_gnss` separate and use the GNSS sensor time for pose interpolation.

## GNSS gaps

Messages with `is_valid=false` and no sensor timestamp mark a gap between the surrounding timed readings. The devkit excludes camera batches in that gap and trims affected batches before the first or after the last timed GNSS reading. It preserves the timestamps of retained batches and records excluded selections in the unused-batch audit.

Timed rows with `is_valid=false` also block interpolation. Valid rows must contain the required fields. Contradictory origins, nonmonotonic timed samples, and other structural errors fail validation. An export needs enough usable timed GNSS data for the selected scenes.

See [sensor and timing conventions](SENSOR_AND_TIMING_CONVENTIONS.md) for the timestamp fields and GNSS channels.
