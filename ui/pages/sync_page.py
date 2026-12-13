# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading
from copy import deepcopy
from pathlib import Path

from gi.repository import Adw, GLib, Gtk

from core import i18n
from core.profiles import load_profiles, save_profiles
from core.rsync_runner import run_rsync, validate_paths
from suite_common.compat import confirm_destructive, select_folder


class SyncPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self._window = window
        self._profiles = load_profiles()
        self._index = 0
        self.set_margin_top(12)
        self.set_margin_bottom(12)
        self.set_margin_start(12)
        self.set_margin_end(12)

        intro = Gtk.Label(label=i18n.t("sync_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)
        howto = Gtk.Label(label=i18n.t("sync_howto"))
        howto.set_wrap(True)
        howto.set_xalign(0)
        howto.add_css_class("dim-label")
        self.append(howto)

        profile_row = Adw.ActionRow(title=i18n.t("profile_label"))
        self._profile_dropdown = Gtk.DropDown.new_from_strings([p["name"] for p in self._profiles])
        self._profile_dropdown.connect("notify::selected", self._on_profile_changed)
        profile_row.add_suffix(self._profile_dropdown)
        self.append(profile_row)

        self._source_row = self._path_row(i18n.t("source_label"), self._pick_source)
        self._dest_row = self._path_row(i18n.t("dest_label"), self._pick_dest)
        self.append(self._source_row)
        self.append(self._dest_row)

        opts = Adw.PreferencesGroup()
        self._archive_row, self._archive_switch = self._switch_row(i18n.t("opt_archive"), True)
        self._delete_row, self._delete_switch = self._switch_row(i18n.t("opt_delete"), False)
        self._dry_row, self._dry_switch = self._switch_row(i18n.t("opt_dry_run"), False)
        for row in (self._archive_row, self._delete_row, self._dry_row):
            opts.add(row)
        self.append(opts)

        actions = Gtk.Box(spacing=8)
        save_btn = Gtk.Button(label=i18n.t("save_profile"))
        save_btn.connect("clicked", self._save_profile)
        run_btn = Gtk.Button(label=i18n.t("run_sync"))
        run_btn.add_css_class("suggested-action")
        run_btn.connect("clicked", self._run_sync)
        actions.append(save_btn)
        actions.append(run_btn)
        self.append(actions)

        self._log = Gtk.TextView()
        self._log.set_editable(False)
        self._log.set_monospace(True)
        scroll = Gtk.ScrolledWindow()
        scroll.set_vexpand(True)
        scroll.set_min_content_height(180)
        scroll.set_child(self._log)
        self.append(scroll)

        self._load_profile(0)

    def _switch_row(self, title: str, active: bool) -> tuple[Adw.ActionRow, Gtk.Switch]:
        row = Adw.ActionRow(title=title)
        switch = Gtk.Switch()
        switch.set_active(active)
        switch.set_valign(Gtk.Align.CENTER)
        row.add_suffix(switch)
        row.set_activatable(False)
        return row, switch

    def _path_row(self, title: str, callback) -> Adw.ActionRow:
        row = Adw.ActionRow(title=title, subtitle="—")
        btn = Gtk.Button(label=i18n.t("browse"))
        btn.connect("clicked", callback)
        row.add_suffix(btn)
        row.set_activatable(False)
        return row

    def _current_profile(self) -> dict:
        return self._profiles[self._index]

    def _load_profile(self, index: int) -> None:
        self._index = index
        profile = self._profiles[index]
        self._source_row.set_subtitle(profile.get("source") or "—")
        self._dest_row.set_subtitle(profile.get("destination") or "—")
        self._archive_switch.set_active(bool(profile.get("archive", True)))
        self._delete_switch.set_active(bool(profile.get("delete", False)))

    def _on_profile_changed(self, _dropdown, _pspec) -> None:
        idx = int(self._profile_dropdown.get_selected())
        if 0 <= idx < len(self._profiles):
            self._load_profile(idx)

    def _pick_source(self, _btn: Gtk.Button) -> None:
        select_folder(self._window, lambda p: self._set_path("source", p, self._source_row))

    def _pick_dest(self, _btn: Gtk.Button) -> None:
        select_folder(self._window, lambda p: self._set_path("destination", p, self._dest_row))

    def _set_path(self, key: str, path: Path, row: Adw.ActionRow) -> None:
        self._current_profile()[key] = str(path)
        row.set_subtitle(str(path))

    def _save_profile(self, _btn: Gtk.Button) -> None:
        profile = self._current_profile()
        profile["archive"] = self._archive_switch.get_active()
        profile["delete"] = self._delete_switch.get_active()
        save_profiles(self._profiles)
        self._append_log(i18n.t("profile_saved"))

    def _run_sync(self, _btn: Gtk.Button) -> None:
        profile = self._current_profile()
        source_raw = str(profile.get("source") or "").strip()
        dest_raw = str(profile.get("destination") or "").strip()
        if not source_raw or not dest_raw:
            self._append_log(i18n.t("need_paths"))
            return
        source = Path(source_raw)
        dest = Path(dest_raw)
        if not source.is_dir() or (dest.exists() and not dest.is_dir()):
            self._append_log(i18n.t("need_paths"))
            return
        # Read GTK state on the main thread, never from the worker.
        archive = self._archive_switch.get_active()
        delete = self._delete_switch.get_active()
        dry_run = self._dry_switch.get_active()
        try:
            validate_paths(source, dest, delete=delete)
        except ValueError as exc:
            self._append_log(i18n.t("error", message=str(exc)))
            return
        if delete and not dry_run:
            confirm_destructive(
                self._window,
                i18n.t("confirm_delete_title"),
                i18n.t("confirm_delete_body", source=str(source), dest=str(dest)),
                i18n.t("confirm_delete_btn"),
                lambda: self._start_sync(source, dest, archive, delete, dry_run),
                cancel_label=i18n.t("cancel"),
            )
            return
        self._start_sync(source, dest, archive, delete, dry_run)

    def _start_sync(self, source: Path, dest: Path, archive: bool, delete: bool, dry_run: bool) -> None:
        def work() -> None:
            try:
                code, output = run_rsync(source, dest, archive=archive, delete=delete, dry_run=dry_run)
                GLib.idle_add(self._append_log, output or f"exit {code}")
            except Exception as exc:  # noqa: BLE001
                GLib.idle_add(self._append_log, i18n.t("error", message=str(exc)))

        threading.Thread(target=work, daemon=True).start()

    def _append_log(self, text: str) -> None:
        buf = self._log.get_buffer()
        end = buf.get_end_iter()
        buf.insert(end, text.rstrip() + "\n")
