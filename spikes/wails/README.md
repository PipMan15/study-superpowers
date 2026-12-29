# Spike 1.2 — Wails pet window (Sprint 1)

**Question (Given/When/Then):** Given Go + Wails v2 and WebView2 on Windows 11,
when we show a frameless, translucent, always-on-top window with a speech bubble
holding a question and four buttons, then the window appears without a frame,
stays above other windows, lets the desktop show through, and the buttons are
clickable — and we can measure time-to-first-window and the binary size.

**Type:** throwaway spike, not production code. `main.go`/`app.go`/frontend exist
only to answer that question. Do not build the real pet app on this.

## Run

```powershell
cd spikes\wails
# Go 1.27.5 and Wails CLI v2.17.6 must be on PATH
wails dev          # or: wails build, then run build\bin\wails.exe
```

The app writes `spikes.log` next to the exe (frontend ready time + click letters).
`build\bin\wails.exe` is the production build.

## What it does

- `main.go`: window options — `Frameless`, `AlwaysOnTop`,
  `WebviewIsTransparent`, `WindowIsTranslucent`,
  `DisableFramelessWindowDecorations`, 420x380.
- `app.go`: `UptimeMS` (process start -> now), `Metric` (frontend measurements),
  `Click` (appends the letter to `spikes.log`).
- Frontend: one white rounded bubble with a question and a 2x2 grid of buttons
  a–d; clicking disables all buttons and shows "Betul! (a)" or
  "Salah — jawapan a". A top strip is `--wails-draggable: drag`.

## Measurements (this machine, Windows 11, 1920x1080)

| What | Result |
|---|---|
| Build (fresh) | 57.6 s (`wails build`) |
| Build (incremental) | 8.8 s |
| Binary | `build\bin\wails.exe` = **11,816,448 bytes (~11.3 MiB)** |
| UI ready (frontend metric) | **~0.36–0.44 s** typical; 1.06 s on first run |
| Click test | letters logged: a (810,450), b (1140,450), d (970,410); c not isolated |
| Window style | exstyle read 0x250108 in the final run (no 0x20/0x80000/0x80 bits); an earlier run read 0x2425096 — inconsistent, needs a cleaner check |
| Background | pixel samples inside the window are solid `12,12,12`; desktop elsewhere is different colour (e.g. `19,87,20`) → **opaque, not transparent** |

## What worked

- `wails build` produces a ~11 MB single exe, within the 10–15 MB estimate.
- Frontend loads in ~0.4 s and the bubble/buttons render.
- Synthetic clicks reach the app and log the clicked letter (a, b, d observed).
- Frameless behaviour: window is 420x380 with no title bar.
- `screenshot.png` — 420x380 crop of the window from the run; white bubble and
  buttons on a solid `#0C0C0C` background (opaque, not transparent).

## What didn't / gotchas

- **Not transparent:** the window background is solid `#0C0C0C` even with
  `WebviewIsTransparent` + `WindowIsTranslucent` and CSS
  `background-color: transparent`. The webview paints an opaque background, so
  the desktop does not show through.
- Always-on-top could not be confirmed from the exstyle read (no 0x80000 bit in
  the final reading), though clicks still landed while other windows were up.
- First build failed: in Wails v2.17 `Frameless`/`AlwaysOnTop` live on
  `options.App`, not `windows.Options` (unknown field). Moved them.
- `wails init` hit a `sum.golang.org` stream error and refuses a non-empty
  directory after a partial init; `GOSUMDB=off` and a clean dir fixed it.
- `FindWindow` by title returned 0 while `Get-Process` showed the window;
  verification uses `MainWindowHandle` instead.
- Initial click coordinates missed the buttons (they sit around x 810–1140,
  y ~450); sweeps were needed.

## Not covered here (later tasks)

Tray icon + show/hide/quit (4.2), start with Windows (4.3), real sprite /
animation (7.1), bridge (5.x), and the stack decision (1.5) — this spike only
answers "can the window exist, respond, and how big/fast is it".

## Verdict: PARTIAL

Build, size and click input work; **transparency is not achieved** (opaque
`#0C0C0C` background) and the always-on-top style is not confirmed. Acceptance
for 1.2 is therefore not fully met. Follow-up: get the webview/window
transparent (e.g. Wails v3 or explicit layered/webview background handling),
re-measure, then pass the numbers to 1.5.