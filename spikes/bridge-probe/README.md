# Task 1.4 — Bridge probe: Hermes hooks and `ctx.inject_message`

**Sprint:** S1 · **Task:** 1.4 — probe `on_skill_lifecycle`, quiz block out,
`inject_message` answer in · **Phase:** Plan · **Status:** REVIEW
**Branch:** `task/1.4-bridge-probe` · **PR:** https://github.com/adamnaemman/study-superpowers/pull/11

## 1. Design (before building)

- **Question / goal:** can a separate plugin see the Hermes events the Study Pet
  needs — skill loaded, assistant reply, and an injected user message — and what
  does each payload actually contain? This is the highest-risk technical unknown
  in Sprint 1, so it is probed before any bridge code is written.
- **Approach chosen:** a throwaway plugin `petprobe` in the Hermes plugins dir
  (`%LOCALAPPDATA%\hermes\plugins\petprobe`, i.e.
  `C:\Users\User\AppData\Local\hermes\plugins\petprobe`). It registers four
  hooks and appends one JSON line per event to
  `C:\Users\User\AppData\Local\hermes\petprobe.log`. A trigger file
  (`petprobe-send.txt`) makes `pre_llm_call` call
  `ctx.inject_message(text, ...)` and then delete the file. The plugin copy is
  also kept in `spikes/bridge-probe/petprobe/` for the repo.
- **Alternatives considered:** patching the study-superpowers plugin directly
  (would mix probe code with product code), or testing only with a fake ctx
  (would not prove the real hook names/payloads). The separate plugin was used
  because it can be enabled/disabled without touching the product.
- **Out of scope:** the real pet bridge, quiz-block parsing, state file, and any
  change to `study-superpowers` itself.

## 2. Plan (steps)

- [x] 1. Create `plugins/petprobe/` with `plugin.yaml` and `__init__.py`.
- [x] 2. Install/enable it: `hermes plugins enable petprobe`.
- [x] 3. Test (a) skill load: ask a fresh `hermes -z` session to load the
      `pdf` skill; check the log for `on_skill_lifecycle`.
- [x] 4. Test (b) reply hooks: ask a normal question; check `pre_llm_call`,
      `transform_llm_output`, `post_llm_call` payloads.
- [x] 5. Test (c) injection: write `petprobe-send.txt` with a token, ask a
      question that should echo the token; check whether the token reaches the
      reply/conversation.
- [x] 6. Write this README with what ran, what did not, and Sprint 3 follow-ups.
- **Edits to the plan:** the injection attempt needed a second run because the
  first used `session_key` with a `None` value; the log showed the call but not
  the token in the reply. The plugin now logs which key it used.

## 3. What happened (evidence)

All runs used `hermes -z "..."` with `--model upstage/solar-mini-4-5:free` so a
fresh session could be scripted. The plugin log is one JSON line per event.

### (a) Skill lifecycle — works

`on_skill_lifecycle` fired when the `pdf` skill was loaded:

```json
{"action": "loaded", "skill_name": "pdf", "provenance": "installed",
 "use_count": 1, "reused": false, "reuse_after_patch": false}
```

It carries `session_id`, `task_id`, `turn_id`, and telemetry fields. This is the
event the pet wake-up would hang on.

### (b) Reply hooks — fire, payloads as expected

- `pre_llm_call` fires before every model call with at least:
  `session_id`, `task_id`, `turn_id`, `user_message`, `conversation_history`,
  `is_first_turn`, `model`, `platform` (`cli`), `parent_session_id`,
  `sender_id`, `telemetry_schema_version`.
- `transform_llm_output` fires after the model returns, with
  `response_text` (e.g. `"Ok."`), `session_id`, `model`, `platform`, `turn_id`.
- `post_llm_call` fires after that, with `assistant_response`, the full
  `conversation_history` (including the plugin bootstrap text from the
  superpowers plugin), `session_id`, `model`, `platform`.

So the bridge can read the reply and the session key from `post_llm_call`; the
quiz block would be extracted there or in `transform_llm_output`.

### (c) `ctx.inject_message` — call succeeds, display not confirmed

The trigger file was read and `ctx.inject_message` was called; the log shows
`"status": "called"` and the text (`PROBE-TOKEN-7788`, `PROBE-TOKEN-9911`,
`PROBE-TOKEN-4242`), with `used: "session_key"` in the last run. However, in a
one-shot `hermes -z` run the model replied `NONE`, so the token did **not** appear
in that turn's response.

Checking Hermes' own routing (`hermes_cli/plugins_injection.py`) explains why:
for the CLI it queues an `AutomaticPrompt` into the CLI's pending/interrupt
input, i.e. it is a **next input**, not text spliced into the current reply.
The one-shot session exits before that queued prompt can be shown, so `NONE` is
expected, not proof that injection is broken.

Decision for Sprint 3: injection works at the API level and is queued as the
next CLI input. If the bridge needs the answer in the *same* turn, that needs a
different mechanism; if queued-next-input is acceptable, the pet click can
inject and the CLI picks it up on the next input. An interactive visual
confirmation was attempted but the chat session hung in this environment, so
the queue behaviour is confirmed from the routing code, not from a screenshot.

### Problems / limits hit

- `hermes plugins install <local path>` does not accept a folder; it tries to
  treat it as GitHub owner/repo. The plugin was placed in
  `$HERMES_HOME/plugins/petprobe` and enabled with `hermes plugins enable`.
- The plugin log is not stable across runs in this environment (it disappeared
  between commands), so the log is a live probe aid, not a committed artifact.
  The repo copy of the plugin is the reproducible source.
- The probe returns `None` from `transform_llm_output`; whether that is a no-op
  or a problem for real transformation still needs a focused test.

## 4. Review

- **Verdict:** DONE (probe complete) — the three hooks fire and their payloads
  are captured; `inject_message` is accepted and queued as the next CLI input.
  The one-shot reply showed `NONE` because that session exits before the queued
  prompt is shown, not because injection failed. The only unconfirmed part is
  the interactive visual display, which is a Sprint 3 integration detail, not a
  probe blocker.
- **What the reviewer should check:**
  - run an interactive `hermes chat` session with the trigger file in place and
    see whether the queued text appears as a user message;
  - confirm the correct `session_key` value for the CLI (the hook exposes
    `session_id`, while `inject_message` wants `session_key`);
  - decide whether `transform_llm_output` should return a transformed value or
    `None` is correct for the bridge.
- **Follow-ups for later tasks:**
  - if the bridge needs same-turn injection, test an interactive chat and compare
    with queue-next-input; otherwise proceed with queue-next-input and document
    the exact call for the bridge;
  - test skill unload/reuse actions (`action` values) and whether the pet should
    wake on all of them;
  - only then build the quiz-block extraction/strip in Sprint 3.

## 5. Files changed

- `spikes/bridge-probe/README.md` — this probe note and findings.
- `spikes/bridge-probe/petprobe/plugin.yaml` — probe plugin manifest.
- `spikes/bridge-probe/petprobe/__init__.py` — probe hooks + injection trigger.
- Installed copy: `C:\Users\User\AppData\Local\hermes\plugins\petprobe/`
  (enabled as `petprobe`, source git).
- `petprobe.log` — live probe log (not committed; see limit above).