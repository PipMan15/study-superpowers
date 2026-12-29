# Study Pet Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship M1 of the Study Pet — a resident Windows desktop companion for the study-superpowers plugin that wakes when a study session starts, quizzes one 4-option MCQ at a time by click, reacts with mood, sleeps after 3 days without study — released as a tagged release at the end of week 14.

**Architecture:** The Hermes plugin stays the bridge: a Python module under `.hermes-plugin/` runs a small localhost HTTP server and a JSON state file, and hooks `on_skill_lifecycle`, `pre_llm_call`, `post_llm_call` / `transform_llm_output` and `ctx.inject_message` to move a structured quiz block between the agent and a separate desktop pet app. The pet app is one process; its stack is chosen in Sprint 1 research (PySide6, Go + Wails, or Flutter Windows).

**Tech Stack:** Python 3 for the plugin side + pytest; pet app stack = Sprint 1 decision.

**Spec:** `docs/superpowers/specs/2026-12-29-study-pet-design.md`

**Gantt:** `docs/superpowers/plans/2026-12-29-study-pet-gantt.xlsx` (14 one-week sprints, start 2026-12-29)

## Global Constraints

- 14 sprints × 1 week; each sprint ends with something that runs.
- Windows 10/11 only.
- Fail open: pet absent or broken ⇒ chat behaves exactly as today.
- Local only (127.0.0.1); no telemetry.
- The pet never steals keyboard focus.
- Install path stays `hermes plugins install adamnaemman/study-superpowers`.
- Quiz: one question at a time, 4 options a–d, clicked in the pet. When the pet is connected every question is a 4-option MCQ (agent writes three distractors).
- Sleep after 3 days without a study session. A study session = any study-superpowers skill load (`on_skill_lifecycle`); a study day = ≥1 load.
- Resident pet: tray icon, starts with Windows, visibly asleep on screen.
- Launch = tagged release at the end of week 14.

## Review Focus

1. User answers in chat instead of clicking → the session must not hang, and mood still updates. (Sprint 10)
2. Pet not running / crashed / port already in use → a study session is unchanged from today. (Sprint 2, Sprint 10)
3. Agent emits a malformed or missing quiz block → the bridge falls back to a plain chat question. (Sprint 3)
4. A second study session starts while a question is pending → the latest session takes over; the old question falls back to chat. (Sprint 10)
5. Days pass without study / the system clock changes → sleep state and streak stay right. (Sprint 9)

## Fixed interfaces (decided here)

- Bridge: `127.0.0.1:8765`, overridable with env `STUDY_PET_PORT`.
  - `GET /state` → `200` JSON: `{"asleep": bool, "mood": "neutral"|"happy"|"sad", "streak": int, "pending_question": {...}|null}`
  - `POST /answer` body `{"letter": "a"|"b"|"c"|"d"}` → `200 {"ok": true}`; `400` on anything else.
- State file: `~/.hermes/study-pet/state.json` (override `STUDY_PET_STATE`), keys:
  `last_study_date` (ISO date | null), `streak` (int), `mood` (str), `asleep` (bool), `pending_question` (dict | null).
- Quiz block, in the assistant reply as a fenced block:

  ```` ```study-pet-quiz ````
  ```` json ````
  `{"question": "...", "options": {"a": "...", "b": "...", "c": "...", "d": "..."}, "answer": "b", "source": "p12"}`
  ```` ``` ````

  The plugin injects (in `pre_llm_call`, only while the pet bridge is alive):
  "The Study Pet is connected. In this turn also emit the next question as a fenced study-pet-quiz JSON block: question, options a–d, answer (letter), source (page). Every question must be a 4-option MCQ — write three plausible distractors."

---

### Sprint 1 — Research and stack decision (week of 2026-12-29)

**Deliverable:** a written stack decision; design doc "Approach B" updated.

**Files:** `spikes/<candidate>/README.md`; `docs/superpowers/specs/2026-12-29-study-pet-stack-decision.md`

- [ ] 1.1 Spike candidate A (PySide6): transparent, frameless, always-on-top window + sprite placeholder + speech bubble with a question and 4 buttons. Record hours to first window and install size.
- [ ] 1.2 Spike candidate B (Go + Wails) — same acceptance.
- [ ] 1.3 Spike candidate C (Flutter Windows) — same acceptance.
- [ ] 1.4 Bridge probe: in a scratch plugin confirm `on_skill_lifecycle` fires when a study skill loads, `post_llm_call` / `transform_llm_output` sees the reply, `ctx.inject_message` delivers a user message into the session on the user's surface; note whether the injected message is displayed.
- [ ] 1.5 Comparison table (time to first window, size, toolchain, risk) → pick a stack → write the decision, update the design doc.
- [ ] 1.6 Commit and push.

**Verification:** the chosen stack's spike opens on the desktop — transparent, always-on-top, buttons clickable.

### 2 — Bridge skeleton (week of 2026-01-05)

**Files:** `.hermes-plugin/study_pet/state.py`, `.hermes-plugin/study_pet/bridge.py`, `tests/test_pet_state.py`, `tests/test_pet_bridge.py`

**Interfaces (Produces):** `state.load() -> dict`, `state.save(data: dict) -> None`; `bridge.make_server(port) -> HTTPServer`; `bridge.start()` called once from `register(ctx)`.

- [ ] 2.1 Test: state load/save round-trip + defaults (`asleep=False`, `mood="neutral"`, `streak=0`, `last_study_date=None`). Implement `state.py` → pass.
- [ ] 2.2 Test: `GET /state` returns the state JSON; `POST /answer` with `{"letter":"b"}` stores it on the pending question and returns `{"ok": true}`; `{"letter":"x"}` → 400. Implement `bridge.py` with `http.server.ThreadingHTTPServer` bound to 127.0.0.1 → pass.
- [ ] 2.3 Call `bridge.start()` once from `register(ctx)`; shut it down on plugin unload; fail open if the port is taken.
- [ ] 2.4 Manual check with curl; commit.

**Verification:** `curl 127.0.0.1:8765/state` returns JSON after a Hermes start.

### 3 — Quiz exchange (week of 2026-01-12)

**Files:** `.hermes-plugin/study_pet/quiz_block.py`, `tests/test_quiz_block.py`, `skills/active-recall/SKILL.md`, `.hermes-plugin/__init__.py`

**Interfaces (Produces):** `quiz_block.extract(text: str) -> dict | None` (parse `study-pet-quiz` fenced JSON; validate keys `question`, `options.a–d`, `answer`, `source`); `quiz_block.strip(text: str) -> str`.

- [ ] 3.1 Tests for `extract` (good block, missing block, malformed JSON) and `strip` (block removed, rest of the reply untouched) → implement → pass.
- [ ] 3.2 `pre_llm_call`: while the bridge is alive, return `{"context": <the pet-listening note>}`; silence otherwise.
- [ ] 3.3 `post_llm_call` / `transform_llm_output`: extract the block → set `pending_question`; strip it from the shown reply.
- [ ] 3.4 `POST /answer` → `ctx.inject_message(f"Jawapan: {letter}", session_key=<owner>)`.
- [ ] 3.5 Edit `skills/active-recall/SKILL.md`: when the pet-listening note is present, emit the block and make every question a 4-option MCQ; without the note, text unchanged.
- [ ] 3.6 Round-trip test with a fake pet (curl): question in state → answer → message in session. Commit.

**Verification:** in a chat, `active-recall` emits the block; state shows `pending_question`; curl an answer; the agent receives "Jawapan: b".

### 4 — Pet window (week of 2026-01-19)

**Files:** the pet app folder chosen in Sprint 1 (`pet-app/`).

- [ ] 4.1 Frameless, transparent, always-on-top window; drag to move; does not steal focus on show.
- [ ] 4.2 Placeholder sprite; tray icon with show/hide/quit; start with Windows (Startup folder or Run key).
- [ ] 4.3 Commit.

**Verification:** the window sits on the desktop, draggable, above other windows, tray icon works.

### 5 — Pet app talks to the bridge (week of 2026-01-26)

- [ ] 5.1 Poll `GET /state` (0.5 s); draw `pending_question` as a speech bubble with 4 buttons; hide when none.
- [ ] 5.2 Click → `POST /answer {"letter": ...}`; ignore double-clicks.
- [ ] 5.3 Test: click reaches the bridge; the session receives "Jawapan: x".

**Verification:** a stubbed question (curl to set state) appears on the pet and a click returns 200.

### 6 — End-to-end quiz loop (week of 2026-02-02)

- [ ] 6.1 Run a real study session: `active-recall` → block → pet shows question → click → agent marks → next question appears on the pet.
- [ ] 6.2 Fix defects found; record the run (screenshot/GIF).
- [ ] 6.3 Commit.

**Verification:** 5 questions answered straight through by clicking, with marking and next question for each. **Milestone: quiz loop live.**

### 7 — Mood (week of 2026-02-09)

- [ ] 7.1 Design the mood sprites: idle / happy / sad (plus the existing asleep / waking), and the bubble look.
- [ ] 7.2 Plugin: on `POST /answer`, compare the letter to `answer` → set `mood` happy/sad in state; reset to `neutral` at the start of a new study session.
- [ ] 7.3 Pet: show the sprite for the current mood; switch back after a few seconds of idle.
- [ ] 7.4 Test: correct answer → happy; wrong answer → sad; chat-typed answer → mood follows the agent's marking.

**Verification:** answering right/wrong visibly changes the pet.

### 8 — Wake on study session (week of 2026-02-16)

- [ ] 8.1 `on_skill_lifecycle` (any study-superpowers skill) → set `asleep=False`, update `last_study_date` + `streak`.
- [ ] 8.2 Pet: asleep → waking → idle transition on that state change.
- [ ] 8.3 Test: with the pet asleep, loading `active-recall` wakes it.

**Verification:** a skill load wakes the pet within a second.

### 9 — Sleep and streak (week of 2026-02-23)

- [ ] 9.1 Sleep rule: if `today - last_study_date > 3 days`, `asleep=True` (evaluated on state read and on plugin start).
- [ ] 9.2 Streak: consecutive study days counted once per day.
- [ ] 9.3 Tests with fake dates: 3 days → awake; 4 days → asleep; streak increments once per day, resets on a missed day.
- [ ] 9.4 Pet shows the asleep state on screen at startup.

**Verification:** fake-date tests pass; pet is visibly asleep after 3 quiet days.

### 10 — Fail-open fallbacks (week of 2026-03-02)

- [ ] 10.1 Dismiss (bubble X) or a 60 s timeout → pending question is re-sent to chat with `inject_message`.
- [ ] 10.2 Pet absent / dead / port taken → no quiz block note, chat works as today (regression test).
- [ ] 10.3 Chat-typed answer counts against the pending question (mood updates from the agent's marking; pending cleared).
- [ ] 10.4 A new study session takes over: cancel a pending question from the old session by falling it back to chat.
- [ ] 10.5 Tests for each; run the whole suite.

**Verification:** killing the pet mid-question leaves the session usable.

### 11 — Polish (week of 2026-03-09)

- [ ] 11.1 Sprite animation / frame timing per state; bubble styling.
- [ ] 11.2 Remember window position across restarts.
- [ ] 11.3 Settings via env or a small config file: port, sleep days, poll interval.
- [ ] 11.4 Commit.

**Verification:** restart keeps position; settings take effect.

### 12 — Docs and install (week of 2026-03-16)

- [ ] 12.1 README section: what the pet is, requirements, install, run, troubleshooting.
- [ ] 12.2 Declare pet-app install/build step (and any Python dependency) in the plugin docs/plugin.yaml.
- [ ] 12.3 Clean-profile install test: fresh Hermes profile, `hermes plugins install adamnaemman/study-superpowers`, follow README.
- [ ] 12.4 Commit.

**Verification:** a fresh profile gets a working pet by following the README only.

### 13 — Review and QA (week of 2026-03-23)

- [ ] 13.1 Code review pass (superpowers:requesting-code-review) → fix findings.
- [ ] 13.2 QA checklist against M1 goals 1–6 in the design doc; log failures, fix or defer with a note.
- [ ] 13.3 Full test suite green; commit.

**Verification:** QA checklist all ticked or explicitly deferred.

### 14 — Launch (week of 2026-03-30)

- [ ] 14.1 Bump `plugin.yaml` version to `0.2.0`; tag `v0.2.0`.
- [ ] 14.2 GitHub release notes: what M1 does, how to install, known limits.
- [ ] 14.3 Demo video/GIF; README verified from the release.
- [ ] 14.4 Announce to collaborators (PR/issue).
- [ ] 14.5 Merge the design and plan PRs.

**Verification:** the tagged release installs on a clean profile and the demo runs.

---

## Self-review notes

- Every M1 goal (wake, quiz, answer return, mood, sleep/presence, launch) has a sprint: 8, 6, 3+5, 7, 9, 14. Done.
- Sprint 1 gates the pet-app stack; sprints 4–11 assume the chosen stack but their acceptance is stack-neutral.
- Deferred to builder per the design doc: exact asset format, HTTP details beyond the fixed block above, startup mechanism specifics.
