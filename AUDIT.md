# Audit — Relay-Linux

Dépôt autonome tiré de `apps/relay` du monorepo `linux-flatpak-suite` (branche
`verif/linux-audit`, 2026-12-13) avec son historique (`git subtree split`). Le code partagé
(`infra/suite_common`) et le kit Uni-UI (`ui_kit/`) sont copiés dans le dépôt.

## Changements à la séparation

- `suite_common/` copié depuis `infra/suite_common` ; le manifest ne référence plus `../../infra`.
- Vérification des mises à jour (opt-in, désactivée par défaut) : cible `Mr-Aurevo-X/Relay-Linux` (au lieu de
  `linux-flatpak-releases`). Tant que le dépôt est privé ou sans release, le bouton affiche
  « Aucune release publiée pour le moment » ; la vérification au démarrage reste silencieuse.
- Tests de `suite_common` (mises à jour, VDF Steam) copiés dans `tests/`.
- Fichiers légaux GPL-3.0-or-later (LICENSE, LICENSE.fr.md, NOTICE, PRIVACY, SECURITY, TERMS,
  THIRD_PARTY_NOTICES, TRADEMARK) adaptés à l'app ; README en anglais.
- `packaging/build-flatpak.sh` produit `dist/io.github.mraurevox.relay.flatpak` ;
  `packaging/RELEASE_NOTES.md` : notes de la release en anglais.
- App-id inchangé (`io.github.mraurevox.relay`), chemins de configuration inchangés
  (`~/.var/app/…/config/Mr-Aurevo-X/linux-flatpak-suite/relay/`) : les données existantes restent.
- Publié le 2026-12-13 avec l'accord de l'utilisateur : dépôt public `Mr-Aurevo-X/Relay-Linux`, release `v1.2.0` (bundle Flatpak GNOME 51 uniquement). Aucun autre réglage GitHub modifié.

## Audit de la suite — Relay — profils rsync

**Vérifié** : page Sync s'ouvre ; rsync réel testé sur fixtures (dry-run sans effet, copie sans `--delete` conserve l'existant, `--delete` reflète la source).

**Corrigé**
- **Destination vide = dossier courant** : `Path("")` → `.` passait la validation, y compris avec `--delete`. Chemins désormais obligatoires, absolus, distincts, sans imbrication ; `--delete` refusé sur `/`, `~` et les dossiers de premier niveau.
- `--delete` hors dry-run demande une confirmation ; le dry-run liste les changements (`--itemize-changes`).
- Interrupteurs GTK lus depuis le thread de travail → lus dans le fil principal.
- « Récursif » désactivé utilisait quand même `-a` → `-r`.

**Reste** : rsync 3.4.1 est compilé dans le Flatpak depuis `download.samba.org` (sha256 épinglé) ; rien d'autre.
