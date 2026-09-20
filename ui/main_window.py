# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from suite_common.window_base import BaseMainWindow
from ui.pages.sync_page import SyncPage


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        super().__init__(
            application,
            default_page="sync",
            nav_items=[("sync", "page_sync")],
            page_factory=self._factory,
        )

    def _factory(self, key: str) -> Gtk.Widget:
        if key == "sync":
            return SyncPage(self)
        raise KeyError(key)
