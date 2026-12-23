"""Stable, structured engine errors."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class ErrorSeverity(StrEnum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    FATAL = "fatal"


@dataclass(frozen=True, slots=True)
class EngineError:
    code: str
    message: str
    severity: ErrorSeverity = ErrorSeverity.ERROR
    field_path: str | None = None
    remediation: str | None = None
    context: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.code.strip():
            raise ValueError("error code must not be empty")
        if not self.message.strip():
            raise ValueError("error message must not be empty")
