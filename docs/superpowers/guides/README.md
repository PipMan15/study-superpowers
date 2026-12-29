# Task guides

One file per task — generated from `docs/superpowers/design/guides.py` by `docs/superpowers/design/build-guides-md.py` (do not edit by hand).

| Task | Sprint | Phase | Title |
|---|---|---|---|
| 1.1 | S1 | Plan | [Spike UI stack A (PySide6): transparent window, sprite, bubble + 4 buttons](1.1.md) |
| 1.2 | S1 | Plan | [Spike UI stack B (Go + Wails) — same acceptance](1.2.md) |
| 1.3 | S1 | Plan | [Spike UI stack C (Flutter Windows) — same acceptance](1.3.md) |
| 1.4 | S1 | Plan | [Bridge probe: on_skill_lifecycle, quiz block out, inject_message answer in](1.4.md) |
| 1.5 | S1 | Plan | [Comparison table + stack decision; update design doc](1.5.md) |
| 2.1 | S2 | Develop | [State module + tests (state.json: last_study_date, streak, mood, asleep)](2.1.md) |
| 2.2 | S2 | Develop | [Bridge HTTP server (GET /state, POST /answer) + tests](2.2.md) |
| 2.3 | S2 | Develop | [Wire bridge start into plugin register; fail open on port clash](2.3.md) |
| 3.1 | S3 | Design | [Quiz block schema + parse/strip tests](3.1.md) |
| 3.2 | S3 | Develop | [active-recall skill: emit quiz block, every question a 4-option MCQ](3.2.md) |
| 3.3 | S3 | Develop | [pre_llm_call pet note · post_llm_call extract · inject_message answer](3.3.md) |
| 3.4 | S3 | Test | [Round-trip test with fake pet (curl)](3.4.md) |
| 4.1 | S4 | Develop | [Pet window: frameless, transparent, always-on-top, draggable](4.1.md) |
| 4.2 | S4 | Develop | [Placeholder sprite + tray icon (show/hide/quit)](4.2.md) |
| 4.3 | S4 | Develop | [Start with Windows](4.3.md) |
| 5.1 | S5 | Develop | [Poll /state; speech bubble with question + 4 buttons](5.1.md) |
| 5.2 | S5 | Develop | [Click → POST /answer; ignore double-click](5.2.md) |
| 5.3 | S5 | Test | [Test: click reaches bridge, session receives answer](5.3.md) |
| 6.1 | S6 | Test | [End-to-end quiz loop: question → click → mark → next question](6.1.md) |
| 6.2 | S6 | Test | [Fix defects; record demo run](6.2.md) |
| 7.1 | S7 | Design | [Design mood sprites (idle / happy / sad) + bubble look](7.1.md) |
| 7.2 | S7 | Develop | [Mood set on answer; reset to neutral at new session](7.2.md) |
| 7.3 | S7 | Test | [Test: right → happy, wrong → sad, chat answer follows marking](7.3.md) |
| 8.1 | S8 | Develop | [Wake on on_skill_lifecycle; update last_study_date + streak](8.1.md) |
| 8.2 | S8 | Develop | [Asleep → waking → idle transition](8.2.md) |
| 8.3 | S8 | Test | [Test: skill load wakes a sleeping pet](8.3.md) |
| 9.1 | S9 | Develop | [Sleep rule (3 days without study) + streak counting](9.1.md) |
| 9.2 | S9 | Test | [Fake-date tests: sleep boundaries, streak reset](9.2.md) |
| 9.3 | S9 | Develop | [Asleep state shown on screen at startup](9.3.md) |
| 10.1 | S10 | Develop | [Dismiss / 60 s timeout → question back to chat](10.1.md) |
| 10.2 | S10 | Test | [Pet absent / dead / port taken → chat works (regression tests)](10.2.md) |
| 10.3 | S10 | Develop | [Chat-typed answer counts; new session takes over](10.3.md) |
| 10.4 | S10 | Test | [Fallback tests + full test suite](10.4.md) |
| 11.1 | S11 | Develop | [Sprite animation + bubble styling](11.1.md) |
| 11.2 | S11 | Develop | [Remember window position; settings (port, sleep days)](11.2.md) |
| 12.1 | S12 | Develop | [README section: install, run, troubleshoot](12.1.md) |
| 12.2 | S12 | Develop | [Declare pet-app install step in plugin docs](12.2.md) |
| 12.3 | S12 | Test | [Clean-profile install test](12.3.md) |
| 13.1 | S13 | Review | [Code review pass + fixes](13.1.md) |
| 13.2 | S13 | Test | [QA checklist against M1 goals](13.2.md) |
| 14.1 | S14 | Launch | [Bump version 0.2.0; tag v0.2.0](14.1.md) |
| 14.2 | S14 | Launch | [Release notes + demo GIF](14.2.md) |
| 14.3 | S14 | Launch | [Announce; merge design + plan PRs](14.3.md) |

Workflow: `docs/superpowers/plans/2026-12-29-study-pet-workflow.md` · rules: `AGENTS.md` (repo root).
