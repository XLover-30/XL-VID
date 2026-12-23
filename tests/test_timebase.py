from fractions import Fraction

import pytest

from xl_vid.timebase import FrameRate, Timebase


def test_fractional_frame_rate_is_exact() -> None:
    rate = FrameRate(60000, 2002)
    assert rate.fraction == Fraction(30000, 1001)
    assert rate.frames_to_seconds(30_000) == Fraction(1001, 1)


def test_seconds_to_frames_requires_explicit_rounding() -> None:
    rate = FrameRate(24)
    assert rate.seconds_to_frames(Fraction(1, 10), rounding="floor") == 2
    assert rate.seconds_to_frames(Fraction(1, 10), rounding="ceil") == 3
    assert rate.seconds_to_frames(Fraction(1, 10), rounding="nearest") == 2


def test_unsupported_rounding_rejected() -> None:
    with pytest.raises(ValueError):
        FrameRate(25).seconds_to_frames(Fraction(1, 1), rounding="bankers")


def test_timebase_validation() -> None:
    with pytest.raises(ValueError):
        Timebase(Fraction(0))
