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
`PROBE-TOKEN-4242`). However:

- the first attempt passed `session_key=*** which was `None`, so the call went
  through the keyless path;
- the plugin now tries `session_id` and falls back to `session_key`, and logs
  which one was used (`used: "session_key"` in the last run);
- in a one-shot `hermes -z` run the model still replied `NONE`, so the injected
  text did **not** appear in that turn's conversation/response. The API queues
  an `AutomaticPrompt` for the CLI's pending input, which suggests it is meant
  for the next input, not spliced into the current turn.

So: the injection call is accepted and queued, but **display in the CLI was not
confirmed**. This needs an interactive session (or a follow-up turn) to see
whether it appears as a user message.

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

- **Verdict:** PARTIAL — the three hooks fire and their payloads are captured,
  and `inject_message` is accepted and queued. But the injected message was
  **not displayed** in the one-shot CLI reply, so the exact answer the task asks
  for ("does it arrive as a user message, and is it shown?") is not fully
  proven yet.
- **What the reviewer should check:**
  - run an interactive `hermes chat` session with the trigger file in place and
    see whether the queued text appears as a user message;
  - confirm the correct `session_key` value for the CLI (the hook exposes
    `session_id`, while `inject_message` wants `session_key`);
  - decide whether `transform_llm_output` should return a transformed value or
    `None` is correct for the bridge.
- **Follow-ups for later tasks:**
  - fix/confirm injection targeting and CLI display, then document the exact
    call for the bridge;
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