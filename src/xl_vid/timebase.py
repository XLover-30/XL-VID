"""Exact rational time primitives for frame-based media timelines.

Canonical timeline values use integer ticks in a rational timebase. Floating point
seconds are intentionally excluded from the domain representation.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True, slots=True)
class Timebase:
    """Number of timeline ticks per second, represented exactly."""

    ticks_per_second: Fraction

    def __post_init__(self) -> None:
        value = Fraction(self.ticks_per_second)
        if value <= 0:
            raise ValueError("ticks_per_second must be positive")
        object.__setattr__(self, "ticks_per_second", value)

    @classmethod
    def from_frame_rate(cls, numerator: int, denominator: int = 1) -> "Timebase":
        """Create a timebase from an exact frame rate (for example 30000/1001)."""
        if numerator <= 0 or denominator <= 0:
            raise ValueError("frame-rate numerator and denominator must be positive")
        return cls(Fraction(numerator, denominator))

    def frames_to_ticks(self, frames: int) -> int:
        """Convert an integral frame count to exact ticks; reject non-integral results."""
        if not isinstance(frames, int):
            raise TypeError("frames must be an integer")
        ticks = Fraction(frames) * self.ticks_per_second / self.ticks_per_second
        if ticks.denominator != 1:
            raise ValueError("frame count cannot be represented as an integer tick")
        return ticks.numerator

    def ticks_to_frames(self, ticks: int) -> int:
        """Interpret integer ticks as frame indices on this frame-rate timebase."""
        if not isinstance(ticks, int):
            raise TypeError("ticks must be an integer")
        return ticks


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
        """Convert exact seconds to frame index with an explicit rounding policy."""
        value = Fraction(seconds) * self.fraction
        if rounding == "floor":
            return value.numerator // value.denominator
        if rounding == "ceil":
            return -(-value.numerator // value.denominator)
        if rounding == "nearest":
            return (2 * value.numerator + value.denominator) // (2 * value.denominator)
        raise ValueError(f"unsupported rounding mode: {rounding}")
