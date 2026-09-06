# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations
from suite_common.i18n_base import set_language as _set, language as _lang, t as _t

_STRINGS: dict[str, dict[str, str]] = {
    "page_sync": {"fr": "Synchroniser", "en": "Sync"},
    "profile_label": {"fr": "Profil", "en": "Profile"},
    "source_label": {"fr": "Source", "en": "Source"},
    "dest_label": {"fr": "Destination", "en": "Destination"},
    "browse": {"fr": "Parcourir", "en": "Browse"},
    "opt_archive": {"fr": "Récursif (-a)", "en": "Recursive (-a)"},
    "opt_delete": {"fr": "Supprimer les fichiers en trop (--delete)", "en": "Delete extraneous (--delete)"},
    "opt_dry_run": {"fr": "Simulation (--dry-run)", "en": "Dry run (--dry-run)"},
    "save_profile": {"fr": "Enregistrer le profil", "en": "Save profile"},
    "run_sync": {"fr": "Lancer rsync", "en": "Run rsync"},
    "profile_saved": {"fr": "Profil enregistré.", "en": "Profile saved."},
    "need_paths": {"fr": "Choisissez source et destination.", "en": "Pick source and destination."},
}


def set_language(lang: str) -> None:
    _set(lang)


def language() -> str:
    return _lang()


def t(key: str, **kwargs: object) -> str:
    code = _lang()
    entry = _STRINGS.get(key, {})
    if key in entry:
        text = entry.get(code) or entry.get("fr") or key
        return text.format(**kwargs) if kwargs else text
    return _t(key, **kwargs)
