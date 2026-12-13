# Relay 1.2.0

First release from the standalone `Relay-Linux` repository. Flatpak only: download
`io.github.mraurevox.relay.flatpak`, check its SHA-256, then
`flatpak install --user -y ./io.github.mraurevox.relay.flatpak` (needs `org.gnome.Platform//51` from Flathub).

Same application ID as before (`io.github.mraurevox.relay`): your settings and data are kept.

## Changes

- New app icon (SVG, with 128/256/512 px PNG).
- Sidebar: rows are always repainted (avoids drawing trails with GTK 4.24 GPU renderers).
- README: the app is marked as beta.
- Source/destination paths are validated; `--delete` asks for confirmation and is refused on `/`, `~` and top-level folders; dry run lists the changes.
- rsync is bundled.
- The update check (manual, or at startup if you turn it on; off by default) now looks at the
  releases of `Mr-Aurevo-X/Relay-Linux`.
- GNOME 51 runtime. Licensed GPL-3.0-or-later; privacy, security and terms documents added.
