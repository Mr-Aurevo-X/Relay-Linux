# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw

from core import i18n
from suite_common.nav import SimpleNav
from suite_common.pages_stub import build_coming_soon_page
from suite_common.window_base import BaseMainWindow


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        page = "sync"
        nav = SimpleNav([(page, i18n.t("page_sync"))], on_selected=self.show_page, initial=page)
        super().__init__(
            application,
            default_page=page,
            page_titles={page: i18n.t("page_sync")},
            page_factory=lambda _k: build_coming_soon_page(),
            nav_widget=nav,
        )
