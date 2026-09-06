# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import json
from copy import deepcopy
from typing import Any

from core.paths import config_dir

DEFAULT_PROFILE = {
    "name": "Default",
    "source": "",
    "destination": "",
    "archive": True,
    "delete": False,
}


def profiles_path():
    return config_dir() / "profiles.json"


def load_profiles() -> list[dict[str, Any]]:
    path = profiles_path()
    if not path.is_file():
        return [deepcopy(DEFAULT_PROFILE)]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return [deepcopy(DEFAULT_PROFILE)]
    if isinstance(data, list) and data:
        return data
    return [deepcopy(DEFAULT_PROFILE)]


def save_profiles(profiles: list[dict[str, Any]]) -> None:
    path = profiles_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(profiles, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
