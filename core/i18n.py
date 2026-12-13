# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations
from suite_common.i18n_base import set_language as _set, language as _lang, t as _t

_STRINGS: dict[str, dict[str, str]] = {
    "page_sync": {"fr": "Synchroniser", "en": "Sync"},
    "sync_intro": {
        "fr": "Relay copie des dossiers avec rsync — utile pour sauvegarder saves, mods, configs ou synchroniser un dossier vers un SSD/NAS. Ce n'est pas lié à Steam directement.",
        "en": "Relay copies folders with rsync — useful to backup saves, mods, configs, or sync a folder to SSD/NAS. Not tied to Steam directly.",
    },
    "sync_howto": {
        "fr": "Choisis un profil, définis source et destination, puis « Lancer rsync ». Exemple : ~/Saves → /run/media/…/Backup/Saves. Utilise « Simulation » pour tester sans écrire.",
        "en": "Pick a profile, set source and destination, then Run rsync. Example: ~/Saves → /run/media/…/Backup/Saves. Use Dry run to test without writing.",
    },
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
    "cancel": {"fr": "Annuler", "en": "Cancel"},
    "confirm_delete_title": {"fr": "Synchroniser avec --delete ?", "en": "Sync with --delete?"},
    "confirm_delete_body": {
        "fr": "Tout fichier présent dans\n{dest}\net absent de\n{source}\nsera supprimé définitivement. Conseil : lancez d'abord un essai à blanc (dry-run).",
        "en": "Every file in\n{dest}\nthat is not in\n{source}\nwill be permanently deleted. Tip: run a dry-run first.",
    },
    "confirm_delete_btn": {"fr": "Synchroniser et supprimer", "en": "Sync and delete"},
    "error": {"fr": "Erreur : {message}", "en": "Error: {message}"},
}


def set_language(lang: str) -> None:
    _set(lang)


def language() -> str:
    return _lang()


def t(key: str, **kwargs: object) -> str:
    code = _lang()
    entry = _STRINGS.get(key, {})
    if entry:
        text = entry.get(code) or entry.get("fr") or key
        return text.format(**kwargs) if kwargs else text
    return _t(key, **kwargs)
