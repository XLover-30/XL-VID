from pathlib import Path

import pytest

from xl_vid.runtime import ColabRuntimeAdapter, RuntimeKind, colab_runtime_paths, detect_runtime, prepare_runtime_paths


def test_runtime_detection_is_conservative() -> None:
    assert detect_runtime({}).kind is RuntimeKind.LOCAL
    assert detect_runtime({"COLAB_RELEASE_TAG": "release"}).kind is RuntimeKind.COLAB
    assert detect_runtime({"COLAB_BACKEND_VERSION": "1"}).ephemeral


def test_colab_adapter_uses_stable_runtime_contract(tmp_path: Path) -> None:
    content = tmp_path / "content"; content.mkdir()
    adapter = ColabRuntimeAdapter(content)
    assert adapter.profile({"COLAB_RELEASE_TAG": "test"}).kind is RuntimeKind.COLAB
    assert adapter.paths().data_root == (content / "xl-vid" / "data").resolve()


def test_colab_paths_keep_data_and_cache_ephemeral(tmp_path: Path) -> None:
    content, drive = tmp_path / "content", tmp_path / "drive"
    content.mkdir(); drive.mkdir()
    paths = colab_runtime_paths(content, drive_root=drive)
    assert paths.data_root.is_relative_to(paths.ephemeral_root)
    assert paths.cache_root.is_relative_to(paths.ephemeral_root)
    assert paths.output_root == (drive / "XL-VID" / "outputs").resolve()


def test_colab_defaults_to_ephemeral_outputs(tmp_path: Path) -> None:
    content = tmp_path / "content"; content.mkdir()
    paths = colab_runtime_paths(content)
    assert paths.output_root.is_relative_to(paths.ephemeral_root)
    assert paths.persistent_root is None


def test_drive_root_must_already_be_mounted(tmp_path: Path) -> None:
    content = tmp_path / "content"; content.mkdir()
    with pytest.raises(ValueError):
        colab_runtime_paths(content, drive_root=tmp_path / "not-mounted")


def test_prepare_creates_declared_runtime_directories(tmp_path: Path) -> None:
    content = tmp_path / "content"; content.mkdir()
    paths = prepare_runtime_paths(colab_runtime_paths(content))
    assert paths.data_root.is_dir() and paths.cache_root.is_dir() and paths.output_root.is_dir()
    assert not (tmp_path / "drive").exists()
