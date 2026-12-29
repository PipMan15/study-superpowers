# Spike 1.3 — Flutter Windows pet window (Sprint 1)

**Question (Given/When/Then):** Given Flutter 3.47 on Windows desktop with
`window_manager`, when we show a frameless, always-on-top, transparent window
with a sprite and a speech bubble holding a question + four buttons, then the
window appears without a frame, stays above other windows, lets the desktop
show through, and the buttons are clickable.

**Type:** throwaway spike — not production code (`spikes/flutter/petspike/` is a
`flutter create` scaffold; do not build on it).

**Verdict: VALIDATED — with one condition:** transparency only works on the
**Skia** renderer. Flutter 3.47 made **Impeller** the default on Windows and its
surface is opaque; the spike disables Impeller in `windows/runner/main.cpp`
(`project.set_impeller_switch(flutter::ImpellerSwitch::Disabled)`). Flutter
docs say that opt-out is temporary and will be removed in a future release —
see Verdict at the bottom.

## Run

```powershell
cd spikes\flutter\petspike
flutter pub get
flutter run -d windows                       # or:
flutter build windows --release
build\windows\x64\runner\Release\petspike.exe
```

Log: `flutter_spike.log` next to the exe (plus stdout) — window-shown time and
`click letter=<x> correct=<bool>` lines.

`screenshot.png` is the window after clicking answer **a** — desktop visible
through the window around the cat and the rounded bubble, "Betul! (a)", buttons
disabled.

## What `lib/main.dart` does

- 360×330 window: `WindowOptions(alwaysOnTop: true, titleBarStyle: hidden,
  skipTaskbar: true, backgroundColor: transparent)` → `setAsFrameless()` →
  `show(inactive: true)` (no focus steal).
- **Transparency:** `flutter_acrylic` → `Window.initialize()` then
  `Window.setEffect(effect: WindowEffect.transparent, color: Colors.transparent)`.
  (Does nothing on Impeller — see below — works on Skia.)
- `windows/runner/main.cpp`: `DartProject project(L"data");`
  `project.set_impeller_switch(flutter::ImpellerSwitch::Disabled);` — this is
  what makes the release build render with Skia + transparent.
- 🐱 emoji sprite (drag = `windowManager.startDragging()`, right-click = close);
  white rounded bubble with question + 4 `OutlinedButton`s; click logs
  `click letter=<x> correct=<bool>`, shows green "Betul! (a)" / red "Salah",
  disables the buttons.

## Toolchain on this machine (cost to know)

- Flutter **3.47.9 stable** / Dart 3.13.7 (`C:\dev\flutter`), Windows 11 26H2.
- **VS Community 2026 needed one extra component**: `C++ CMake tools for
  Windows` (`Microsoft.VisualStudio.Component.VC.CMake.Project`). Without it
  `flutter build windows` stops with *"Unable to find suitable Visual Studio
  toolchain"* even though MSVC + Windows SDK are installed. Installed via the
  VS installer (`setup.exe modify --add …`), needs admin (UAC).
- **Windows Developer Mode** must be ON (registry
  `HKLM\…\AppModelUnlock\AllowDevelopmentWithoutDevLicense = 1`, admin) — a
  native plugin (`flutter_acrylic`) otherwise fails the build with *"Building
  with plugins requires symlink support"*.
- Packages: `window_manager 0.6.0`, `flutter_acrylic 1.1.4`.
  `window_manager` 0.6.x **moved the old API to `legacy.dart`**: import
  `package:window_manager/legacy.dart` for `windowManager` / `WindowOptions`
  (the default `window_manager.dart` is now the nativeapi `Window`/`WindowManager`).

## Measurements

| What | Result |
|---|---|
| Flutter / Dart | 3.47.9 stable / 3.13.7 |
| First successful build (window_manager only) | **44.6 s** |
| Build after adding flutter_acrylic | **120.9 s** (plugin compile) |
| Incremental rebuild (after main.cpp edit) | ~15 s |
| **Time to first window** — Skia (final): process start → visible window | **426 ms** |
| Time to first window — Impeller (default, earlier build) | **2199 ms** |
| Time window shown after Dart `main()` (log) | 283–641 ms |
| Release size | **27.6 MB**, 16 files (`flutter_windows.dll` 21.3 MB, `cnativeapi.dll` 1.5 MB, `petspike.exe` 0.09 MB) |
| Window exstyle (Win32 `GetWindowLong(GWL_EXSTYLE)`) | `0x108` → **TOPMOST ✓**, LAYERED ✗, TOOLWINDOW ✗ |
| Real click at option a (`mouse_event`) | log `click letter=a correct=true`; screenshot "Betul! (a)" |
| **Transparency — Skia renderer** | **✓** — desktop visible around cat and rounded bubble (screenshot) |
| Transparency — Impeller (default) | ✗ — opaque window, no `WS_EX_LAYERED` |

## What worked

- **Transparent window** — `flutter_acrylic` `WindowEffect.transparent` on the
  Skia renderer: desktop text visible around the sprite and through the rounded
  corners of the bubble; no layered-window hack needed.
- **Frameless** — no title bar or border.
- **Always on top** — `WS_EX_TOPMOST` set on the window (`0x8` in exstyle).
- **Clickable buttons** — a real mouse click logged `click letter=a correct=true`,
  feedback turned green and the buttons disabled.
- Drag via `windowManager.startDragging()` (implemented, not automated-tested).
- Emoji sprite renders in colour.

## What didn't / gotchas

- **Impeller (Flutter 3.47's default Windows renderer) breaks transparency.**
  With Impeller (`OpenGLESSDF`) `WindowEffect.transparent` does nothing — window
  stays opaque (no `WS_EX_LAYERED`); tried with effect after show and before
  show. Switching to Skia fixed it in two ways:
  - debug: `flutter run -d windows --no-enable-impeller` → transparency worked
    immediately (first confirmation);
  - release: `project.set_impeller_switch(flutter::ImpellerSwitch::Disabled)`
    in `windows/runner/main.cpp` (flags are ignored in release, per Flutter
    docs) → transparency works in the built exe too.
  `FLUTTER_ENGINE_SWITCHES` env vars and `--enable-impeller=false` args did NOT
  switch a release build — only the `main.cpp` call did.
- **Impeller also doubled startup** on this machine: 2199 ms → 426 ms to first
  window with Skia.
- **Taskbar**: `skipTaskbar: true` did not set `WS_EX_TOOLWINDOW` — the taskbar
  entry was not verified as hidden.
- **API churn**: `window_manager` 0.6.0 moved `windowManager`/`WindowOptions` to
  `legacy.dart` (deprecated; the default import is the new nativeapi API).
- **Dart shadowing bug** hit during the spike: a method `answer()` shadowed the
  top-level `const answer` → `correct=false` for the right letter. Renamed the
  const to `correctLetter` → `correct=true`.
- **First click after launch** was swallowed (window shown inactive — the click
  just activated it); the second click registered. Note for the real build:
  the pet window may need to take the click on activation.

## Surprises

- Setting up the Flutter Windows toolchain was more work than the spike itself:
  one missing VS component (admin) + Developer Mode (admin) + a package API
  rename. On a fresh machine expect 15–30 min + two admin prompts before the
  first build.
- `flutter doctor`'s "MSVC v142" message is misleading on VS 2026 — what it
  actually checks is `VC.Tools.x86.x64` + `VC.CMake.Project` via vswhere.
- The transparency bug was purely the renderer; one line in `main.cpp` flipped
  a 3-attempt failure into a working transparent window AND halved startup.

## Verdict: VALIDATED (condition: Skia renderer)

All acceptance checks pass on the Skia build: frameless ✓, always-on-top ✓,
transparent ✓ (screenshot), clickable 4-button bubble ✓ (real click logged,
feedback shown), 27.6 MB release, 426 ms to first window.

**Condition / risk for the real build:** transparency needs the Impeller
opt-out (`ImpellerSwitch::Disabled`) and Flutter's docs say that opt-out will
be removed in a future Flutter release ("Fallback options will be removed in a
future release"), so a future Flutter upgrade may break the transparent window.
Budget a guard task (pin the Flutter version, or re-test on upgrade; fallback =
opaque rounded window, or another stack). Everything else — the familiar
Flutter/Dart workflow from the FYP, small release size — is a real plus compared
to PySide6 (1.1: 0.84 s, 238 MB venv, transparent by default).
