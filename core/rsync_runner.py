# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


def rsync_binary() -> str:
    for candidate in ("/app/bin/rsync", "/usr/bin/rsync", "rsync"):
        if candidate == "rsync" or Path(candidate).is_file():
            return candidate
    raise FileNotFoundError("rsync not found")


def build_command(
    source: Path,
    destination: Path,
    *,
    archive: bool = True,
    delete: bool = False,
    dry_run: bool = False,
) -> list[str]:
    if not source.is_dir():
        raise ValueError("Source must be an existing directory")
    destination.mkdir(parents=True, exist_ok=True)
    cmd = [rsync_binary(), "-a", "-h", "--info=progress2"]
    if archive:
        cmd.append("--recursive")
    if delete:
        cmd.append("--delete")
    if dry_run:
        cmd.append("--dry-run")
    cmd.extend([f"{source}/", f"{destination}/"])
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
    proc = subprocess.run(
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
    return shutil.which(rsync_binary()) is not None or Path("/app/bin/rsync").is_file()
