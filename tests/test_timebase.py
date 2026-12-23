from fractions import Fraction

import pytest

from xl_vid.timebase import FrameRate, Timebase


def test_fractional_frame_rate_is_exact() -> None:
    rate = FrameRate(60000, 2002)
    assert rate.fraction == Fraction(30000, 1001)
    assert rate.frames_to_seconds(30_000) == Fraction(1001, 1)


def test_seconds_to_frames_has_explicit_rounding() -> None:
    rate = FrameRate(24)
    assert rate.seconds_to_frames(Fraction(1, 10), rounding="floor") == 2
    assert rate.seconds_to_frames(Fraction(1, 10), rounding="ceil") == 3
    assert rate.seconds_to_frames(Fraction(1, 10), rounding="nearest") == 2


def test_nearest_rounding_ties_away_from_zero() -> None:
    rate = FrameRate(2)
    assert rate.seconds_to_frames(Fraction(1, 4), rounding="nearest") == 1
    assert rate.seconds_to_frames(Fraction(-1, 4), rounding="nearest") == -1


def test_unsupported_rounding_rejected() -> None:
    with pytest.raises(ValueError):
        FrameRate(25).seconds_to_frames(Fraction(1, 1), rounding="bankers")


def test_timebase_frame_conversion_and_alignment() -> None:
    rate = FrameRate(30000, 1001)
    # Two ticks per frame: an odd tick is not frame-aligned.
    clock = Timebase(Fraction(60000, 1001))
    assert clock.frames_to_ticks(300, rate) == 600
    assert clock.ticks_to_frames(600, rate) == 300
    with pytest.raises(ValueError):
        clock.ticks_to_frames(599, rate)


def test_timebase_rejects_unrepresentable_frame_duration() -> None:
    rate = FrameRate(30000, 1001)
    clock = Timebase(Fraction(24))
    with pytest.raises(ValueError):
        clock.frame_duration_ticks(rate)


def test_timebase_validation() -> None:
    with pytest.raises(ValueError):
        Timebase(Fraction(0))
