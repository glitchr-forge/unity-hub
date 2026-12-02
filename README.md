# Forge Hub (`io.glitchr.forgehub`)

Forge Hub in the Unity editor. **Tools ▸ Forge Hub ▸ Open Forge Hub** starts the free desktop app; when it is not
installed, the editor offers its download page (or to locate it, if it was installed elsewhere).

[Forge Hub](https://glitchr-studio.github.io/hub/) is a free desktop app for macOS, Windows and Linux
(Rust and Tauri) that keeps your Unity work in one place, beside Unity Hub or in its place:

- **Projects**: Unity Hub's list, folders added by hand and watched folders, in one list filtered by name, tag and
  version, each with its picture, editor version, packages and links;
- **Installs**: every Unity editor found, the versions projects use that are missing, installed in one click;
- **New project**: from Glitch Art Studio's template or Unity's, with the studio's tools added;
- **Packages without opening Unity**: install, update or remove from any source (Forge stores, UPM registries, Git,
  GitHub owners), written into the project's manifest;
- **Licences**: packages bought on a Forge, their keys kept and checked, shared with Forge Store in the editor.

## Menu

| Item | What it does |
|---|---|
| Tools ▸ Forge Hub ▸ Open Forge Hub | Starts the app: `/Applications` or `~/Applications` (macOS), `%LOCALAPPDATA%\Forge Hub` or `Program Files\Forge Hub` (Windows), `/usr/bin/unity-hub-desktop` or an AppImage in `~/Applications` (Linux), or the place located by hand |
| Tools ▸ Forge Hub ▸ Download Forge Hub | Forge Hub's site, https://glitchr-studio.github.io/hub/, where each release is downloaded |
| Tools ▸ Forge Hub ▸ Locate Forge Hub... | Where the app is, when it is elsewhere (kept per user, in EditorPrefs) |
| Tools ▸ Forge Hub ▸ About Forge Hub | The logo, whether the app is installed, and these buttons |

## Install

Package Manager ▸ **+** ▸ **Install package from git URL…**:

```
https://github.com/glitchr-forge/unity-hub.git
```

Unity 6000.0 or later. Editor only: nothing is added to a build. This package is MIT licensed.
