"""Transport-neutral, immutable sensor frames and deterministic reference operations."""
from dataclasses import dataclass
from math import isfinite
from typing import Literal, Sequence

Modality = Literal["rgb", "depth", "lwir"]

@dataclass(frozen=True, slots=True)
class Frame:
    sensor_id: str
    clock_id: str
    timestamp_ns: int
    modality: Modality
    width: int
    height: int
    unit: str
    values: tuple[float, ...]

    def __post_init__(self):
        if not isinstance(self.sensor_id, str) or not self.sensor_id.strip() or not isinstance(self.clock_id, str) or not self.clock_id.strip():
            raise ValueError("sensor and clock identifiers required")
        if type(self.timestamp_ns) is not int or self.timestamp_ns < 0:
            raise ValueError("timestamp must be nonnegative integer ns")
        if type(self.width) is not int or type(self.height) is not int or min(self.width, self.height) < 1:
            raise ValueError("positive integer dimensions required")
        units = {"rgb": {"uint8"}, "depth": {"m"}, "lwir": {"K", "raw_count"}}
        if self.modality not in units or self.unit not in units[self.modality]:
            raise ValueError("unsupported modality/unit")
        values = tuple(self.values)
        if len(values) != self.width * self.height * (3 if self.modality == "rgb" else 1):
            raise ValueError("invalid row-major frame length")
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in values):
            raise ValueError("numeric samples required")
        if self.modality == "rgb" and any(not isfinite(v) or not 0 <= v <= 255 or int(v) != v for v in values):
            raise ValueError("RGB requires finite uint8 samples")
        object.__setattr__(self, "values", values)

@dataclass(frozen=True, slots=True)
class FrameQuality:
    valid_fraction: float
    minimum: float | None
    maximum: float | None
    mean: float | None

def measure_quality(frame: Frame) -> FrameQuality:
    """Descriptive sample metrics, not calibrated image or sensor accuracy."""
    valid = [v for v in frame.values if isfinite(v) and
             (frame.modality != "depth" or v > 0) and
             (frame.modality != "lwir" or (v > 0 if frame.unit == "K" else v >= 0))]
    if not valid:
        return FrameQuality(0.0, None, None, None)
    return FrameQuality(len(valid) / len(frame.values), min(valid), max(valid),
                        sum(v / len(valid) for v in valid))

def pair_frames(left: Sequence[Frame], right: Sequence[Frame], max_delta_ns: int) -> list[tuple[Frame, Frame]]:
    """Greedy chronological one-to-one pairing on one explicit clock.

    Nearest eligible right frame, ties prefer the earlier timestamp.
    No clock conversion, spatial registration or optimal global assignment.
    """
    if type(max_delta_ns) is not int or max_delta_ns < 0:
        raise ValueError("nonnegative integer tolerance required")
    if len({f.clock_id for f in (*left, *right)}) > 1:
        raise ValueError("clock domains differ; synchronize first")
    if any(len({f.sensor_id for f in stream}) > 1 for stream in (left, right)):
        raise ValueError("each stream must have one sensor")
    available = sorted(right, key=lambda f: f.timestamp_ns)
    result = []
    for frame in sorted(left, key=lambda f: f.timestamp_ns):
        if not available:
            break
        index = min(range(len(available)), key=lambda i: (abs(frame.timestamp_ns - available[i].timestamp_ns), available[i].timestamp_ns))
        if abs(frame.timestamp_ns - available[index].timestamp_ns) <= max_delta_ns:
            result.append((frame, available.pop(index)))
    return result
