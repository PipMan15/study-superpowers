# Spike 1.3 — Flutter Windows pet window (Sprint 1)

**Question (Given/When/Then):** Given Flutter 3.47 on Windows desktop with
`window_manager`, when we show a frameless, always-on-top, transparent window
with a sprite and a speech bubble holding a question + four buttons, then the
window appears without a frame, stays above other windows, lets the desktop
show through, and the buttons are clickable.

**Type:** throwaway spike — not production code (`spikes/flutter/petspike/` is a
`flutter create` scaffold; do not build on it).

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

`screenshot.png` is the window after clicking answer **a** ("Betul! (a)",
buttons disabled).

## What `lib/main.dart` does

- 360×330 window: `WindowOptions(alwaysOnTop: true, titleBarStyle: hidden,
  skipTaskbar: true, backgroundColor: transparent)` → `setAsFrameless()` →
  `show(inactive: true)` (no focus steal).
- Tries transparency with `flutter_acrylic` → `Window.setEffect(WindowEffect.transparent)`.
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
| Incremental rebuild | ~25–26 s |
| **Time to first window** (process start → visible window, external poll) | **2199 ms** |
| Time window shown after Dart `main()` (log) | 217–641 ms |
| Release size | **27.6 MB**, 16 files (`flutter_windows.dll` 21.3 MB, `cnativeapi.dll` 1.5 MB, `petspike.exe` 0.09 MB) |
| Window exstyle (Win32 `GetWindowLong(GWL_EXSTYLE)`) | `0x108` → **TOPMOST ✓**, LAYERED ✗, TOOLWINDOW ✗ |
| Real click at option a (`mouse_event`) | log `click letter=a correct=true`; screenshot shows "Betul! (a)" |
| Transparency | **✗** after 3 attempts (see below) |

## What worked

- **Frameless** — no title bar or border (screenshot).
- **Always on top** — `WS_EX_TOPMOST` set on the window (`0x8` in exstyle).
- **Clickable buttons** — a real mouse click logged `click letter=a correct=true`,
  feedback turned green and the buttons disabled.
- Drag via `windowManager.startDragging()` (implemented, not automated-tested).
- Emoji sprite renders in colour (Impeller backend `OpenGLESSDF`).

## What didn't / gotchas

- **Transparency fails** — the window stays opaque around the bubble. Tried:
  1. `WindowOptions(backgroundColor: Colors.transparent)` + `setBackgroundColor(Colors.transparent)`
     → screenshot opaque, exstyle has no `WS_EX_LAYERED`.
  2. `flutter_acrylic` `WindowEffect.transparent` after `show()` → same.
  3. Same effect called **before** `show()` → same.
  Flutter Windows does not give a per-pixel transparent surface out of the box;
  `flutter_acrylic`'s transparent effect (SetWindowCompositionAttribute accent
  gradient) does not make the Impeller surface see-through. A real fix needs
  Win32 layered-window / DWM work or another package — not found in this spike.
- **Taskbar**: `skipTaskbar: true` did not set `WS_EX_TOOLWINDOW` — the taskbar
  entry was not verified as hidden.
- **API churn**: `window_manager` 0.6.0 moved `windowManager`/`WindowOptions` to
  `legacy.dart` (deprecated; the default import is the new nativeapi API).
- **Dart shadowing bug** hit during the spike: a method `answer()` shadowed the
  top-level `const answer` → `correct=false` for the right letter. Renamed the
  const to `correctLetter` → `correct=true`.

## Surprises

- Setting up the Flutter Windows toolchain was more work than the spike itself:
  one missing VS component (admin) + Developer Mode (admin) + a package API
  rename. On a fresh machine expect 15–30 min + two admin prompts before the
  first build.
- `flutter doctor`'s "MSVC v142" message is misleading on VS 2026 — what it
  actually checks is `VC.Tools.x86.x64` + `VC.CMake.Project` via vswhere.

## Verdict: PARTIAL

Frameless, always-on-top, draggable, clickable bubble — **works**.
**Transparency — does not work** with the standard packages on this setup, and a
transparent window is a core requirement for a floating pet.

**Recommendation for the real build:** if Flutter is the chosen stack, open a
dedicated task to solve transparency (Win32 layered window / DWM workaround or a
different window package) — budget real time and a fallback plan (opaque
rounded window). Compare with PySide6 (spike 1.1): same window, transparent
out of the box, 0.84 s to first window, 238 MB `PySide6-Essentials` venv.
