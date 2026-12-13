# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from core.rsync_runner import UnsafeSyncError, build_command, run_rsync, validate_paths

needs_rsync = pytest.mark.skipif(shutil.which("rsync") is None, reason="rsync not installed")


def _tree(root: Path) -> tuple[Path, Path]:
    src = root / "src"
    dst = root / "dst"
    (src / "sub").mkdir(parents=True)
    (src / "a.txt").write_text("a")
    (src / "sub" / "b.txt").write_text("b")
    dst.mkdir()
    (dst / "extra.txt").write_text("only in destination")
    return src, dst


@pytest.mark.parametrize(
    ("source", "dest"),
    [
        ("", "/tmp/x"),
        ("src", "dst"),  # relative paths (an empty profile field used to mean the CWD)
    ],
)
def test_rejects_missing_or_relative_paths(source: str, dest: str) -> None:
    with pytest.raises(ValueError):
        validate_paths(Path(source), Path(dest), delete=False)


def test_rejects_overlapping_paths(tmp_path: Path) -> None:
    src, _ = _tree(tmp_path)
    with pytest.raises(UnsafeSyncError):
        validate_paths(src, src, delete=False)
    with pytest.raises(UnsafeSyncError):
        validate_paths(src, src / "sub", delete=False)
    with pytest.raises(UnsafeSyncError):
        validate_paths(src / "sub", src, delete=True)


def test_delete_refused_on_home_and_root(tmp_path: Path, isolated_home: Path) -> None:
    src, _ = _tree(tmp_path)
    for dest in (Path("/"), isolated_home, isolated_home.parent):
        with pytest.raises(UnsafeSyncError):
            validate_paths(src, dest, delete=True)


def test_command_is_argv_with_separator(tmp_path: Path) -> None:
    src, dst = _tree(tmp_path)
    cmd = build_command(src, dst, delete=True, dry_run=True)
    assert "--delete" in cmd and "--dry-run" in cmd
    assert cmd[-3:] == ["--", f"{src.resolve()}/", f"{dst.resolve()}/"]


@needs_rsync
def test_dry_run_changes_nothing(tmp_path: Path) -> None:
    src, dst = _tree(tmp_path)
    code, _ = run_rsync(src, dst, delete=True, dry_run=True)
    assert code == 0
    assert (dst / "extra.txt").exists()
    assert not (dst / "a.txt").exists()


@needs_rsync
def test_sync_without_delete_keeps_extra_files(tmp_path: Path) -> None:
    src, dst = _tree(tmp_path)
    code, _ = run_rsync(src, dst)
    assert code == 0
    assert (dst / "sub" / "b.txt").read_text() == "b"
    assert (dst / "extra.txt").exists()
    assert (src / "a.txt").read_text() == "a"


@needs_rsync
def test_sync_with_delete_mirrors(tmp_path: Path) -> None:
    src, dst = _tree(tmp_path)
    code, _ = run_rsync(src, dst, delete=True)
    assert code == 0
    assert not (dst / "extra.txt").exists()
    assert sorted(p.name for p in dst.rglob("*")) == ["a.txt", "b.txt", "sub"]
    assert (src / "a.txt").exists()
