"""Conservative runtime capability primitives (WP-0101 foundation)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum


class CapabilityState(StrEnum):
    SUPPORTED = "supported"
    LIMITED = "limited"
    UNSUPPORTED = "unsupported"
    UNKNOWN = "unknown"


class PreflightStatus(StrEnum):
    READY = "ready"
    READY_WITH_WARNINGS = "ready_with_warnings"
    BLOCKED = "blocked"
    NEEDS_USER_DECISION = "needs_user_decision"


@dataclass(frozen=True, slots=True)
class Measurement:
    name: str
    state: CapabilityState
    value: str | int | float | bool | None = None
    source: str = "not-probed"
    confidence: float = 0.0
    observed_at: datetime | None = None

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("measurement name must not be empty")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
        if self.observed_at is not None and self.observed_at.tzinfo is None:
            raise ValueError("observed_at must be timezone-aware")


@dataclass(frozen=True, slots=True)
class CapabilitySnapshot:
    runtime: str
    measurements: tuple[Measurement, ...]
    captured_at: datetime

    def __post_init__(self) -> None:
        if not self.runtime.strip():
            raise ValueError("runtime must not be empty")
        if self.captured_at.tzinfo is None:
            raise ValueError("captured_at must be timezone-aware")

    @classmethod
    def unknown(cls, runtime: str) -> "CapabilitySnapshot":
        now = datetime.now(timezone.utc)
        return cls(
            runtime=runtime,
            measurements=(
                Measurement(
                    name="ffmpeg",
                    state=CapabilityState.UNKNOWN,
                    source="not-probed",
                    observed_at=now,
                ),
                Measurement(
                    name="available_memory",
                    state=CapabilityState.UNKNOWN,
                    source="not-probed",
                    observed_at=now,
                ),
                Measurement(
                    name="writable_storage",
                    state=CapabilityState.UNKNOWN,
                    source="not-probed",
                    observed_at=now,
                ),
            ),
            captured_at=now,
        )
