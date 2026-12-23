from __future__ import annotations

import os
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Mapping, Protocol


class RuntimeKind(StrEnum):
    LOCAL = "local"
    COLAB = "colab"


@dataclass(frozen=True, slots=True)
class RuntimeProfile:
    kind: RuntimeKind
    platform: str
    ephemeral: bool


class RuntimeAdapter(Protocol):
    """Runtime-specific implementation consumed through a stable interface."""

    def profile(self, environ: Mapping[str, str] | None = None) -> RuntimeProfile: ...

    def paths(self, *, drive_root: Path | None = None) -> "RuntimePaths": ...


@dataclass(frozen=True, slots=True)
class RuntimePaths:
    ephemeral_root: Path
    data_root: Path
    cache_root: Path
    output_root: Path
    persistent_root: Path | None = None


def detect_runtime(environ: Mapping[str, str] | None = None) -> RuntimeProfile:
    """Detect Colab from explicit markers; otherwise use a conservative local profile."""
    env = os.environ if environ is None else environ
    is_colab = bool(env.get("COLAB_RELEASE_TAG") or env.get("COLAB_BACKEND_VERSION"))
    return RuntimeProfile(RuntimeKind.COLAB if is_colab else RuntimeKind.LOCAL, os.name, is_colab)


def colab_runtime_paths(content_root: Path = Path("/content"), *, drive_root: Path | None = None) -> RuntimePaths:
    """Keep data/cache ephemeral; use Drive for outputs only when explicitly supplied."""
    content = content_root.expanduser().resolve()
    if not content.exists() or not content.is_dir():
        raise ValueError("Colab content root must be an existing directory")
    ephemeral = (content / "xl-vid").resolve()
    persistent = None
    output_root = ephemeral / "outputs"
    if drive_root is not None:
        drive = drive_root.expanduser().resolve()
        if not drive.exists() or not drive.is_dir():
            raise ValueError("Drive root must be an existing mounted directory")
        persistent = (drive / "XL-VID").resolve()
        output_root = persistent / "outputs"
    return RuntimePaths(ephemeral, ephemeral / "data", ephemeral / "cache", output_root, persistent)


def prepare_runtime_paths(paths: RuntimePaths) -> RuntimePaths:
    """Create only the directories represented by the supplied path policy."""
    for path in (paths.data_root, paths.cache_root, paths.output_root):
        path.mkdir(parents=True, exist_ok=True)
    return paths


@dataclass(frozen=True, slots=True)
class ColabRuntimeAdapter:
    """Initial adapter implementation; local/Windows/Linux adapters can follow this contract."""

    content_root: Path = Path("/content")

    def profile(self, environ: Mapping[str, str] | None = None) -> RuntimeProfile:
        detected = detect_runtime(environ)
        if detected.kind is not RuntimeKind.COLAB:
            raise RuntimeError("ColabRuntimeAdapter requires Colab environment markers")
        return detected

    def paths(self, *, drive_root: Path | None = None) -> RuntimePaths:
        return colab_runtime_paths(self.content_root, drive_root=drive_root)
