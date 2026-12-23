"""Portable configuration and safe path-root validation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class AppConfig:
    data_root: Path
    cache_root: Path
    allowed_media_roots: tuple[Path, ...]

    def __post_init__(self) -> None:
        if not self.allowed_media_roots:
            raise ValueError("at least one allowed media root is required")
        roots = tuple(path.expanduser().resolve() for path in self.allowed_media_roots)
        object.__setattr__(self, "allowed_media_roots", roots)
        object.__setattr__(self, "data_root", self.data_root.expanduser().resolve())
        object.__setattr__(self, "cache_root", self.cache_root.expanduser().resolve())

    def is_media_path_allowed(self, candidate: Path) -> bool:
        """Check the resolved path (including existing symlink targets) against allowed roots."""
        try:
            resolved = candidate.expanduser().resolve(strict=False)
            return any(
                resolved == root or root in resolved.parents
                for root in self.allowed_media_roots
            )
        except (OSError, RuntimeError, ValueError):
            # Resolution failures, including symlink loops, fail closed.
            return False
