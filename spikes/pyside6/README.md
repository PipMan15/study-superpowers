# Spike 1.1 — PySide6 pet window (Sprint 1)

**Question (Given/When/Then):** Given a Python 3.12 venv with PySide6, when we
show a frameless, translucent, always-on-top widget with a sprite and a speech
bubble holding a question + four buttons, then the window appears on Windows
without a frame, stays above other windows, lets the desktop show through, and
the buttons are clickable.

**Type:** throwaway spike — not production code. Do not build on `spike.py`;
it exists to answer the question above (task 1.1 of the Sprint 1 plan).

## Run

```bash
cd spikes/pyside6
python -m venv .venv                 # Python 3.12
.venv\Scripts\activate
pip install PySide6                  # full package; see size note below
python spike.py                      # Esc or right-click to close
```

`screenshot.png` is the window after clicking answer **a** (shows feedback
"Betul! (a)" and disabled buttons).

## What `spike.py` does

- `QWidget` with `Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool`,
  `WA_TranslucentBackground`, `WA_ShowWithoutActivating`, fixed 360×330.
- Placeholder sprite (emoji), speech bubble (`QFrame#bubble`, white, rounded)
  with one question label and four `QPushButton`s (a–d).
- Click a button → prints `click letter=<x> correct=<bool>` and shows the
  feedback line; buttons disable.
- Drag with left mouse; right-click or Esc closes.

## Measurements (this machine, Windows 11)

| What | Result |
|---|---|
| Time to first window (process start → `showEvent`, incl. imports) | **0.84 s** |
| Window flags confirmed via Win32 `GetWindowLong(GWL_EXSTYLE)` | `0x80088` = `WS_EX_TOPMOST` + `WS_EX_LAYERED` (transparent) + `WS_EX_TOOLWINDOW` (no taskbar button) |
| Window size / position | 360×330 at (780, 435) — no frame |
| Click test (real mouse event via `mouse_event` at button a) | log: `[50.38s] click letter=a correct=True`, feedback "Betul! (a)" |
| Answer logic (offscreen test) | `a` → "Betul! (a)"; `b` → "Salah — jawapan a" |
| `pip install PySide6` (full) + venv | **~700 MB** (PySide6 678 MB: Essentials + Addons + WebEngine/PDF) |
| `pip install PySide6-Essentials` venv (measured separately) | **238 MB** — and the same `spike.py` runs fine on it |
| Python / PySide6 | Python 3.12, PySide6 6.12.1 |

## What worked

- Frameless + transparent + always-on-top + no taskbar button — all in the
  widget flags; desktop text is visible around the bubble (see screenshot).
- Rounded bubble via Qt stylesheet; buttons clickable, hover border works.
- `WA_ShowWithoutActivating` keeps focus where it was (window appeared without
  taking typing focus from the editor behind it).
- Dragging implemented in 10 lines (`mousePress/Move/ReleaseEvent`).

## What didn't / gotchas

- **Full `PySide6` is heavy**: ~700 MB installed because it pulls
  Essentials + Addons (+ WebEngine/PDF). `PySide6-Essentials` alone is 238 MB
  and is enough for this window — use that in the real build.
- The window has no title bar, so Alt-Tab/taskbar cannot reach it — that is
  intended (tray icon comes in task 4.2) but it means Esc/right-click is the
  only way out of this spike.
- Fixed-size window: the feedback label appearing shifts the layout a little
  (spike is `setFixedSize(360, 330)`); the real app should size to content.

## Not covered here (later tasks)

Tray icon + show/hide/quit (4.2), start with Windows (4.3), real sprite /
animation (7.1), talking to the bridge (5.x). This spike only answers the
"can the window exist and be clicked" question.

## Verdict: VALIDATED

Evidence: the window ran from the venv, Win32 reported
TOPMOST + LAYERED + TOOLWINDOW, a real click on answer **a** produced the
expected log line and the "Betul! (a)" feedback, and the screenshot shows the
desktop through the transparent window.

**Recommendation for the real build:** PySide6 works for the pet window.
Use `PySide6-Essentials` (238 MB, not 700 MB), same flags as `spike.py`, and
add a tray icon so the frameless window can be quit.
