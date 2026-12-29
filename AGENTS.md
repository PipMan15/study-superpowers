# Study Pet — agent guide (read this before any task)

This repo builds **Study Pet**: a desktop pet companion for the Hermes
`study-superpowers` plugin. The work is planned as 14 weekly sprints / 43 tasks
in `docs/superpowers/plans/2026-12-29-study-pet-plan.md`.

The plan is fixed and small. Do **one task at a time**, follow the loop below,
and leave the paper trail the reviewer reads.

## 0. Start Hermes in this folder

Hermes loads this file from its working directory — the folder you are in
when you run `hermes` (the CLI uses the launch directory, not `terminal.cwd`).
Inside the repo any subfolder works (the git-root AGENTS.md is loaded), but
starting from your home folder loads nothing.

```powershell
cd <path-to-your-clone>\study-superpowers
hermes
```

PowerShell shortcut — add once to `$PROFILE` (`notepad $PROFILE`):

```powershell
function studypet { Set-Location '<path-to-your-clone>\study-superpowers'; hermes @args }
```

then type `studypet` in any new PowerShell window.

## 1. Find your task

- **Step-by-step guide for your task:** `docs/superpowers/guides/<task-id>.md`
  (e.g. `docs/superpowers/guides/1.2.md`). Open the md — do NOT guess the steps.
- Task list + sprint goals: `docs/superpowers/plans/2026-12-29-study-pet-plan.md`
  (index: `docs/superpowers/guides/README.md`)
- Design intent: `docs/superpowers/specs/2026-12-29-study-pet-design.md`
- Team/sprint workflow: `docs/superpowers/plans/2026-12-29-study-pet-workflow.md`

If a task is still unclear after reading its guide: stop and ask the human.
Do not invent scope.

## 2. The per-task loop (mandatory)

1. **Branch**: `git checkout main && git pull`, then
   `git checkout -b task/<task-id>-<short-slug>` (e.g. `task/1.2-wails-spike`).
2. **Design** (2–5 lines → report §1): what/why, approach, alternatives,
   out of scope. With the superpowers plugin this is `brainstorming`.
3. **Plan** (report §2): the numbered steps from your guide become a checkbox
   list; adjust to reality and note the edits.
4. **Do it** one step at a time. Run the commands and paste the REAL output
   into the report. Spikes live in `spikes/<stack>/` with a README: question
   (Given/When/Then), how to run, measurements, what worked / didn't,
   **Verdict: VALIDATED | PARTIAL | INVALIDATED** + recommendation, screenshot.
5. **Verify** with evidence, not "it should work": command output, screenshot,
   measured numbers. If you cannot verify, say so.
6. **Report**: copy `docs/superpowers/reports/TEMPLATE.md` to
   `docs/superpowers/reports/sprint-<NN>/<task-id>-<short-name>.md`
   (e.g. `sprint-01/1.1-pyside6-spike.md`) and fill all 5 sections:
   Design · Plan · What happened (evidence) · Review (verdict) · Files changed.
   Verdict: DONE / PARTIAL / BLOCKED.
7. **Commit, push, PR**:
   `git add <files>` → `git commit -m "task <id>: <what>"` →
   `git push -u origin task/<id>-<slug>` →
   `gh pr create --base main --title "Task <id>: <title>" --body "<summary>"`
   (Windows gh: `C:/Program Files/GitHub CLI/gh.exe`).
8. **Tell the human**: PR link + one-line summary + anything they must decide.
   On the tracker (`docs/superpowers/design/study-pet-roadmap.html`) the chip
   moves TO DO → DOING → REVIEW → DONE — the human moves it.

`main` is protected: PRs only, 1 approving review required. Never push to main.

## 3. Rules that do not bend

- **Never invent results.** A failed command is a result: paste the error,
  mark the task BLOCKED or PARTIAL, say what is needed.
- **One task = one branch = one PR.** Do not bundle other tasks.
- **Do not edit** the plan, `docs/superpowers/design/guides.py`, the tracker
  HTML, or the design docs during a sprint task. If a step looks wrong, write
  it under Review → follow-ups in the report and tell the human.
- **Definition of done per phase:** Plan = notes + decision · Design = spec + ok ·
  Develop = code + test + commit · Test = passes · Review = reviewed ·
  Launch = tag + notes.
- **Windows:** a venv is `spikes/<stack>/.venv` (git-ignored — never commit it);
  its Python is `spikes/<stack>/.venv/Scripts/python.exe`. Repo scripts run with
  Python 3.11+.
- **If the superpowers plugin/skills are not installed** on your Hermes, do the
  same loop by hand from this file — the report matters more than the ceremony.

## 4. Repo map

| Path | What |
|---|---|
| `docs/superpowers/specs/` | design doc (Study Pet behaviour, milestones) |
| `docs/superpowers/plans/` | 14-week plan, Gantt xlsx, workflow doc |
| `docs/superpowers/guides/` | one md guide per task (generated from guides.py) |
| `docs/superpowers/reports/` | one report per task (`TEMPLATE.md`) |
| `docs/superpowers/design/` | tracker HTML, FigCraft design, DeckCraft deck, builders |
| `spikes/` | throwaway spikes: `spikes/pyside6/` done; wails / flutter next |
| `.hermes-plugin/` | Hermes plugin entry (hook, skill registration) |
| `skills/` | the 9 study-superpowers skill files (plugin content) |

## 5. Current state (29 Dec 2026, Sprint 1)

- **1.1 PySide6 spike — done**: `spikes/pyside6/` (first window 0.84 s,
  238 MB `PySide6-Essentials` venv, window flags verified) — PR #6.
- **1.2 Wails spike, 1.3 Flutter spike, 1.4 bridge probe — not started.**
- **1.5 stack decision** — draft deck:
  `docs/superpowers/design/study-pet-stack-compare.deckcraft` (7 slides).
  The real decision happens only after 1.2 and 1.3 report their numbers.
- Tracker status is per-browser localStorage — ask the human what is done.

## 6. When stuck

1. Re-read your task's guide and the workflow doc.
2. Look for a worked example in the repo: `spikes/pyside6/README.md`,
   `docs/superpowers/reports/`.
3. Write what you tried + the exact error into the report.
4. Tell the human: "Blocked at step N: <error>. Options: A … B …".
