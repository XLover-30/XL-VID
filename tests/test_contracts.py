from datetime import datetime
from pathlib import Path

import pytest

from xl_vid.capabilities import CapabilitySnapshot, CapabilityState, Measurement, PreflightStatus
from xl_vid.config import AppConfig
from xl_vid.errors import EngineError
from xl_vid.preflight import PreflightResult


def test_unknown_capabilities_are_explicit() -> None:
    snapshot = CapabilitySnapshot.unknown("test-runtime")
    assert snapshot.runtime == "test-runtime"
    assert all(item.state is CapabilityState.UNKNOWN for item in snapshot.measurements)


def test_measurement_rejects_invalid_confidence() -> None:
    with pytest.raises(ValueError):
        Measurement("gpu", CapabilityState.UNKNOWN, confidence=1.5)


def test_measurement_requires_timezone_aware_timestamp() -> None:
    with pytest.raises(ValueError):
        Measurement("gpu", CapabilityState.UNKNOWN, observed_at=datetime(2026, 1, 1))


def test_blocked_preflight_requires_reason() -> None:
    with pytest.raises(ValueError):
        PreflightResult(PreflightStatus.BLOCKED)


def test_ready_preflight_has_no_diagnostics() -> None:
    warning = EngineError("WARN", "notice")
    with pytest.raises(ValueError):
        PreflightResult(PreflightStatus.READY, warnings=(warning,))


def test_config_restricts_media_roots(tmp_path: Path) -> None:
    allowed = tmp_path / "media"
    allowed.mkdir()
    config = AppConfig(tmp_path / "data", tmp_path / "cache", (allowed,))
    assert config.is_media_path_allowed(allowed / "clip.mp4")
    assert not config.is_media_path_allowed(tmp_path / "outside.mp4")


def test_config_resolves_symlinks_before_allow_root_check(tmp_path: Path) -> None:
    allowed = tmp_path / "allowed"
    outside = tmp_path / "outside"
    allowed.mkdir()
    outside.mkdir()
    link = allowed / "escape"
    try:
        link.symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("symlink creation is unavailable on this runner")
    config = AppConfig(tmp_path / "data", tmp_path / "cache", (allowed,))
    assert not config.is_media_path_allowed(link / "secret.mp4")


def test_engine_error_requires_stable_identity() -> None:
    with pytest.raises(ValueError):
        EngineError("", "missing code")
