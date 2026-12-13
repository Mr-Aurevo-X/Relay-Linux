# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

_HOST_FLATPAK_SPAWN = Path("/usr/bin/flatpak-spawn")


class UnsafeSyncError(ValueError):
    """Raised when a source/destination pair could destroy data (overlap, --delete on / or ~)."""


def _inside_flatpak() -> bool:
    return Path("/.flatpak-info").exists()


def rsync_binary() -> list[str]:
    """argv prefix to run rsync: bundled, local, or (inside Flatpak) the host's rsync."""
    for candidate in ("/app/bin/rsync", "/usr/bin/rsync"):
        if Path(candidate).is_file():
            return [candidate]
    found = shutil.which("rsync")
    if found:
        return [found]
    if _inside_flatpak() and _HOST_FLATPAK_SPAWN.is_file():
        # The GNOME runtime ships no rsync: use the host's (needs org.freedesktop.Flatpak).
        return [str(_HOST_FLATPAK_SPAWN), "--host", "rsync"]
    raise FileNotFoundError("rsync not found")


def validate_paths(source: Path, destination: Path, *, delete: bool) -> tuple[Path, Path]:
    if not str(source).strip() or not str(destination).strip():
        raise UnsafeSyncError("Source and destination are required")
    if not source.is_absolute() or not destination.is_absolute():
        raise UnsafeSyncError("Source and destination must be absolute paths")
    if not source.is_dir():
        raise ValueError("Source must be an existing directory")
    src = source.resolve()
    dst = destination.resolve()
    if src == dst:
        raise UnsafeSyncError("Source and destination are the same folder")
    if src in dst.parents:
        raise UnsafeSyncError("Destination is inside the source folder")
    if dst in src.parents:
        raise UnsafeSyncError("Source is inside the destination folder")
    if delete:
        protected = {Path("/"), Path.home().resolve(), Path.home().resolve().parent}
        if dst in protected or len(dst.parts) <= 2:
            raise UnsafeSyncError(f"--delete refused on {dst}")
    return src, dst


def build_command(
    source: Path,
    destination: Path,
    *,
    archive: bool = True,
    delete: bool = False,
    dry_run: bool = False,
) -> list[str]:
    src, dst = validate_paths(source, destination, delete=delete)
    if not dry_run:
        dst.mkdir(parents=True, exist_ok=True)
    cmd = [*rsync_binary(), "-a" if archive else "-r", "-h", "--info=progress2,stats1"]
    if delete:
        cmd.append("--delete")
    if dry_run:
        cmd.extend(["--dry-run", "--itemize-changes"])
    cmd.extend(["--", f"{src}/", f"{dst}/"])
    return cmd


def run_rsync(
    source: Path,
    destination: Path,
    *,
    archive: bool = True,
    delete: bool = False,
    dry_run: bool = False,
) -> tuple[int, str]:
    cmd = build_command(
        source,
        destination,
        archive=archive,
        delete=delete,
        dry_run=dry_run,
    )
    proc = subprocess.run(  # noqa: S603 — argv list, no shell
        cmd,
        capture_output=True,
        text=True,
        check=False,
    )
    output = (proc.stdout or "") + (proc.stderr or "")
    return proc.returncode, output


def has_rsync() -> bool:
    try:
        rsync_binary()
    except FileNotFoundError:
        return False
    return True
