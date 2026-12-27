# Relay

> **Beta** — this app is still in beta: expect bugs and changes. Please report issues.

Save and run rsync profiles from a simple window.

[![Latest release](https://img.shields.io/github/v/release/MrAurevo/Relay-Linux?style=flat-square&label=&color=e53935)](https://github.com/MrAurevo/Relay-Linux/releases)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue?style=flat-square)](LICENSE)
![Platform: Linux (Flatpak)](https://img.shields.io/badge/platform-Linux%20%7C%20Flatpak-informational?style=flat-square)

![Relay: main window](docs/screenshots/relay.png)

*Main window. Example screenshot: all the data shown is made up, nothing in it is real.*

## Features

- Profiles with source, destination and options (archive, recursive, `--delete`).
- Dry run shows what would change before anything is copied.
- Paths are checked first: they must be absolute, distinct and not nested; `--delete` asks for confirmation and is refused on `/`, your home folder or top-level folders.
- rsync is bundled in the Flatpak.
- French and English interface, light and dark themes.

## Install (Flatpak only)

Download `io.github.mraurevox.relay.flatpak` from [the releases page](https://github.com/MrAurevo/Relay-Linux/releases), check it against the SHA-256 published with the release, then:

```bash
flatpak install --user -y flathub org.gnome.Platform//51
flatpak install --user -y ./io.github.mraurevox.relay.flatpak
flatpak run io.github.mraurevox.relay
```

## Build from source

You need `flatpak`, `flatpak-builder`, the GNOME 51 SDK and Python 3.11+ (for the tests).

```bash
flatpak install --user -y flathub org.gnome.Sdk//51 org.gnome.Platform//51
./packaging/build-flatpak.sh            # writes dist/io.github.mraurevox.relay.flatpak
flatpak install --user -y --reinstall dist/io.github.mraurevox.relay.flatpak
flatpak run io.github.mraurevox.relay
```

Run the tests (fixtures only, never your real Steam folder or saves):

```bash
./scripts/run-tests.sh
```

Layout: `main.py`, `core/` (logic), `ui/` (pages), `ui_kit/` (Uni-UI kit, vendored),
`suite_common/` (shared Mr-Aurevo-X helpers, vendored), `packaging/flatpak/`, `tests/`.
Audit notes: [AUDIT.md](AUDIT.md).

## Privacy

- No telemetry, no account, no analytics.
- No network access at startup. **Check for updates** sends one anonymous request to `api.github.com` (releases list of `MrAurevo/Relay-Linux`), only when you click it or if you turn on **Settings → Check for updates on startup** (off by default).
- Settings and data stay on this computer, under `~/.var/app/io.github.mraurevox.relay/`.

Details: [PRIVACY.md](PRIVACY.md).

## Support the project

If the app saves you time, you can support the author: https://mraurevo.com/#support.
Donations are voluntary, not a license fee, and buy no support, update or right; see [TERMS.md](TERMS.md).

## Security

Please report vulnerabilities privately: see [SECURITY.md](SECURITY.md).

## Contributing

Issues are welcome (bugs, ideas); pull requests are not accepted.

## Disclaimer

> [!IMPORTANT]
> **Provided as is, without warranty of any kind.** You use it at your own risk. To the extent permitted by law, the author is not liable for any damage or loss of data.
>
> **The only official downloads are the [releases of this repository](https://github.com/MrAurevo/Relay-Linux/releases).** The author is not responsible for copies, modified versions or downloads offered anywhere else.

## License

GPL-3.0-or-later, see [LICENSE](LICENSE) ([French summary](LICENSE.fr.md), [NOTICE](NOTICE)).
Third-party components: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); names and icon: [TRADEMARK.md](TRADEMARK.md).

---

https://mraurevo.com
