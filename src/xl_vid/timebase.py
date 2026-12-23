"""Exact rational time primitives for frame-based media timelines.

All canonical durations are integer ticks in a rational timebase. A sequence
chooses a timebase that can represent its frame boundaries exactly; conversion
from source clocks must be explicit and must never silently use float seconds.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True, slots=True)
class Timebase:
    """A number of integer ticks per second."""

    ticks_per_second: Fraction

    def __post_init__(self) -> None:
        value = Fraction(self.ticks_per_second)
        if value <= 0:
            raise ValueError("ticks_per_second must be positive")
        object.__setattr__(self, "ticks_per_second", value)

    @classmethod
    def from_frame_rate(cls, numerator: int, denominator: int = 1) -> "Timebase":
        """Create a minimal ticks-per-second clock for a frame rate."""
        if numerator <= 0 or denominator <= 0:
            raise ValueError("frame-rate numerator and denominator must be positive")
        return cls(Fraction(numerator, denominator))

    def frame_duration_ticks(self, frame_rate: "FrameRate") -> int:
        """Return one frame's duration in ticks, requiring exact representation."""
        ticks = self.ticks_per_second / frame_rate.fraction
        if ticks.denominator != 1:
            raise ValueError("timebase cannot exactly represent this frame duration")
        return ticks.numerator

    def frames_to_ticks(self, frames: int, frame_rate: "FrameRate") -> int:
        if not isinstance(frames, int):
            raise TypeError("frames must be an integer")
        return frames * self.frame_duration_ticks(frame_rate)

    def ticks_to_frames(self, ticks: int, frame_rate: "FrameRate") -> int:
        if not isinstance(ticks, int):
            raise TypeError("ticks must be an integer")
        duration = self.frame_duration_ticks(frame_rate)
        frames, remainder = divmod(ticks, duration)
        if remainder:
            raise ValueError("tick value is not aligned to a frame boundary")
        return frames


@dataclass(frozen=True, slots=True)
class FrameRate:
    """A normalized exact frame rate."""

    numerator: int
    denominator: int = 1

    def __post_init__(self) -> None:
        if self.numerator <= 0 or self.denominator <= 0:
            raise ValueError("frame-rate numerator and denominator must be positive")
        normalized = Fraction(self.numerator, self.denominator)
        object.__setattr__(self, "numerator", normalized.numerator)
        object.__setattr__(self, "denominator", normalized.denominator)

    @property
    def fraction(self) -> Fraction:
        return Fraction(self.numerator, self.denominator)

    def frames_to_seconds(self, frames: int) -> Fraction:
        if not isinstance(frames, int):
            raise TypeError("frames must be an integer")
        return Fraction(frames * self.denominator, self.numerator)

    def seconds_to_frames(self, seconds: Fraction, *, rounding: str = "floor") -> int:
        """Convert exact seconds to a frame index with explicit rounding."""
        value = Fraction(seconds) * self.fraction
        if rounding == "floor":
            return value.numerator // value.denominator
        if rounding == "ceil":
            return -(-value.numerator // value.denominator)
        if rounding == "nearest":
            # Ties round away from zero; timeline media durations are non-negative.
            if value < 0:
                return -self.seconds_to_frames(-value / self.fraction, rounding="nearest")
            return (2 * value.numerator + value.denominator) // (2 * value.denominator)
        raise ValueError(f"unsupported rounding mode: {rounding}")
