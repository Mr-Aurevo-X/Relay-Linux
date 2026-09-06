# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from core import i18n
from suite_common.nav import SimpleNav
from suite_common.window_base import BaseMainWindow
from ui.pages.sync_page import SyncPage


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        nav = SimpleNav(
            [("sync", i18n.t("page_sync"))],
            on_selected=self.show_page,
            initial="sync",
        )
        super().__init__(
            application,
            default_page="sync",
            page_titles={"sync": i18n.t("page_sync")},
            page_factory=self._factory,
            nav_widget=nav,
        )

    def _factory(self, key: str) -> Gtk.Widget:
        if key == "sync":
            return SyncPage(self)
        raise KeyError(key)
