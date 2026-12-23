"""Operation preflight result contract; actual probes arrive in later work packages."""

from __future__ import annotations

from dataclasses import dataclass

from .capabilities import PreflightStatus
from .errors import EngineError


@dataclass(frozen=True, slots=True)
class PreflightResult:
    status: PreflightStatus
    errors: tuple[EngineError, ...] = ()
    warnings: tuple[EngineError, ...] = ()

    def __post_init__(self) -> None:
        if self.status is PreflightStatus.BLOCKED and not self.errors:
            raise ValueError("blocked preflight must include at least one error")
        if self.status is PreflightStatus.READY and (self.errors or self.warnings):
            raise ValueError("ready preflight cannot contain errors or warnings")
        if self.status is PreflightStatus.READY_WITH_WARNINGS and not self.warnings:
            raise ValueError("ready-with-warnings must include a warning")
        if self.status is PreflightStatus.NEEDS_USER_DECISION and not self.warnings:
            raise ValueError("user decision result must describe the decision required")
