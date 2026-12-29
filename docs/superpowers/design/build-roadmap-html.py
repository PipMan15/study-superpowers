# Build the interactive Study Pet roadmap HTML (Board + Sprint Flow views, localStorage progress)
import json, html
from datetime import date, timedelta

START = date(2026, 12, 29)

def sd(i):
    s = START + timedelta(days=7 * (i - 1))
    return s, s + timedelta(days=6)

def dstr(i):
    s, e = sd(i)
    if s.year != e.year:
        return f"{s.day} {s.strftime('%b %Y')} – {e.day} {e.strftime('%b %Y')}"
    if s.month == e.month:
        return f"{s.day}–{e.day} {e.strftime('%b')}"
    return f"{s.day} {s.strftime('%b')} – {e.day} {e.strftime('%b')}"

PHASES = ["Plan", "Design", "Develop", "Test", "Review", "Launch"]
PHASE_COLOR = {"Plan": "#4F46E5", "Design": "#0891B2", "Develop": "#16A34A",
               "Test": "#D97706", "Review": "#7C3AED", "Launch": "#DC2626"}
DOD = {"Plan": ["notes", "decision"], "Design": ["spec", "ok"], "Develop": ["code", "test", "commit"],
       "Test": ["passes"], "Review": ["reviewed"], "Launch": ["tag", "notes"]}

TASKS = [
    (1, "1.1", "Plan", "Spike UI stack A (PySide6): transparent window, sprite, bubble + 4 buttons"),
    (1, "1.2", "Plan", "Spike UI stack B (Go + Wails) — same acceptance"),
    (1, "1.3", "Plan", "Spike UI stack C (Flutter Windows) — same acceptance"),
    (1, "1.4", "Plan", "Bridge probe: on_skill_lifecycle, quiz block out, inject_message answer in"),
    (1, "1.5", "Plan", "Comparison table + stack decision; update design doc"),
    (2, "2.1", "Develop", "State module + tests (state.json: last_study_date, streak, mood, asleep)"),
    (2, "2.2", "Develop", "Bridge HTTP server (GET /state, POST /answer) + tests"),
    (2, "2.3", "Develop", "Wire bridge start into plugin register; fail open on port clash"),
    (3, "3.1", "Design", "Quiz block schema + parse/strip tests"),
    (3, "3.2", "Develop", "active-recall skill: emit quiz block, every question a 4-option MCQ"),
    (3, "3.3", "Develop", "pre_llm_call pet note · post_llm_call extract · inject_message answer"),
    (3, "3.4", "Test", "Round-trip test with fake pet (curl)"),
    (4, "4.1", "Develop", "Pet window: frameless, transparent, always-on-top, draggable"),
    (4, "4.2", "Develop", "Placeholder sprite + tray icon (show/hide/quit)"),
    (4, "4.3", "Develop", "Start with Windows"),
    (5, "5.1", "Develop", "Poll /state; speech bubble with question + 4 buttons"),
    (5, "5.2", "Develop", "Click → POST /answer; ignore double-click"),
    (5, "5.3", "Test", "Test: click reaches bridge, session receives answer"),
    (6, "6.1", "Test", "End-to-end quiz loop: question → click → mark → next question"),
    (6, "6.2", "Test", "Fix defects; record demo run"),
    (7, "7.1", "Design", "Design mood sprites (idle / happy / sad) + bubble look"),
    (7, "7.2", "Develop", "Mood set on answer; reset to neutral at new session"),
    (7, "7.3", "Test", "Test: right → happy, wrong → sad, chat answer follows marking"),
    (8, "8.1", "Develop", "Wake on on_skill_lifecycle; update last_study_date + streak"),
    (8, "8.2", "Develop", "Asleep → waking → idle transition"),
    (8, "8.3", "Test", "Test: skill load wakes a sleeping pet"),
    (9, "9.1", "Develop", "Sleep rule (3 days without study) + streak counting"),
    (9, "9.2", "Test", "Fake-date tests: sleep boundaries, streak reset"),
    (9, "9.3", "Develop", "Asleep state shown on screen at startup"),
    (10, "10.1", "Develop", "Dismiss / 60 s timeout → question back to chat"),
    (10, "10.2", "Test", "Pet absent / dead / port taken → chat works (regression tests)"),
    (10, "10.3", "Develop", "Chat-typed answer counts; new session takes over"),
    (10, "10.4", "Test", "Fallback tests + full test suite"),
    (11, "11.1", "Develop", "Sprite animation + bubble styling"),
    (11, "11.2", "Develop", "Remember window position; settings (port, sleep days)"),
    (12, "12.1", "Develop", "README section: install, run, troubleshoot"),
    (12, "12.2", "Develop", "Declare pet-app install step in plugin docs"),
    (12, "12.3", "Test", "Clean-profile install test"),
    (13, "13.1", "Review", "Code review pass + fixes"),
    (13, "13.2", "Test", "QA checklist against M1 goals"),
    (14, "14.1", "Launch", "Bump version 0.2.0; tag v0.2.0"),
    (14, "14.2", "Launch", "Release notes + demo GIF"),
    (14, "14.3", "Launch", "Announce; merge design + plan PRs"),
]

SPRINT = {
    1: ("Pick the pet's UI stack with evidence.",
        "Chosen stack's spike opens on the desktop: transparent, always-on-top, buttons clickable; decision written", "Stack decided"),
    2: ("A local server and state file the pet can talk to.",
        "curl 127.0.0.1:8765/state returns JSON after a Hermes start", None),
    3: ("A question travels agent → pet, and the clicked answer travels back.",
        "active-recall emits the block; state holds pending_question; curl answer → agent gets 'Jawapan: b'", None),
    4: ("A transparent, always-on-top pet window that lives on the desktop.",
        "Window sits on the desktop, draggable, above other windows; tray works", None),
    5: ("The pet shows the live question and posts the click.",
        "Stubbed question appears on the pet; a click returns 200", None),
    6: ("A whole quiz runs by clicking the pet — start to finish.",
        "5 questions answered by clicking straight through, agent marks each", "Quiz loop live"),
    7: ("The pet visibly reacts to right and wrong answers.",
        "Answering right/wrong visibly changes the pet; chat answer follows the agent's marking", None),
    8: ("Starting a study session wakes the pet.",
        "A skill load wakes the pet within a second", None),
    9: ("The pet sleeps after 3 quiet days; the streak is counted.",
        "Fake-date tests pass; pet visibly asleep after 3 quiet days", None),
    10: ("The pet can break without breaking the study session.",
         "Killing the pet mid-question leaves the session usable; all fallback tests pass", "M1 feature-complete"),
    11: ("A pet that feels good to live with every day.",
         "Restart keeps position; settings take effect", None),
    12: ("A stranger can install it from the README alone.",
         "A fresh profile gets a working pet following the README only", None),
    13: ("Prove M1 works — review, fix, check every goal.",
         "QA checklist all ticked or explicitly deferred; test suite green", None),
    14: ("v0.2.0 tagged and released.",
         "Tagged release installs on a clean profile and the demo runs", "LAUNCH · v0.2.0"),
}

sprints = []
for i in range(1, 15):
    goal, done, ms = SPRINT[i]
    s, e = sd(i)
    sprints.append({"id": i, "dates": dstr(i), "goal": goal, "done": done, "ms": ms,
                    "w": s.strftime("%d/%m")})

data = {
    "sprints": sprints,
    "tasks": [{"id": tid, "sprint": sp, "phase": ph, "text": tx} for sp, tid, ph, tx in TASKS],
    "phaseColor": PHASE_COLOR,
    "phases": PHASES,
    "dod": DOD,
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides import GUIDES
data["guides"] = GUIDES

PIX = """
<svg class="mascot" width="58" height="58" viewBox="0 0 58 58" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="58" height="58" rx="14" fill="#EEF0FE"/>
  <rect x="14" y="10" width="6" height="6" fill="#4F46E5"/>
  <rect x="20" y="14" width="6" height="6" fill="#4F46E5"/>
  <rect x="38" y="10" width="6" height="6" fill="#4F46E5"/>
  <rect x="32" y="14" width="6" height="6" fill="#4F46E5"/>
  <rect x="14" y="20" width="30" height="24" fill="#4F46E5"/>
  <rect x="20" y="14" width="18" height="6" fill="#4F46E5"/>
  <rect x="14" y="44" width="30" height="6" fill="#4F46E5"/>
  <rect x="20" y="28" width="4" height="6" fill="#FFFFFF"/>
  <rect x="34" y="28" width="4" height="6" fill="#FFFFFF"/>
  <rect x="16" y="36" width="4" height="2" fill="#F9A8D4"/>
  <rect x="38" y="36" width="4" height="2" fill="#F9A8D4"/>
  <rect x="26" y="38" width="6" height="2" fill="#FFFFFF"/>
</svg>
"""

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Study Pet — 14-Week Roadmap</title>
<style>
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; background: #F7F5F1; overflow-x: hidden; }
  body { font-family: Inter, "Segoe UI", sans-serif; color: #1F2430; -webkit-font-smoothing: antialiased; }
  button { font: inherit; color: inherit; }
  .page { width: 100%; max-width: 1440px; margin: 0 auto; padding: 30px 40px 26px; }
  .hero { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 10px; }
  .kicker { font-family: 'Space Mono', Consolas, monospace; font-size: 11px; font-weight: 700; letter-spacing: 2.4px; color: #8A91A0; text-transform: uppercase; margin-bottom: 6px; }
  h1 { font-size: 44px; font-weight: 800; letter-spacing: -1.2px; line-height: 1.05; margin: 0 0 8px; color: #1B1F2A; }
  .sub { font-size: 14px; color: #6A7286; margin: 0; line-height: 1.5; }
  .brand { display: flex; align-items: center; gap: 12px; padding-top: 4px; }
  .brand-name { font-size: 15px; font-weight: 700; }
  .brand-sub { font-size: 11px; color: #8A91A0; margin-top: 2px; }
  .toolbar { display: flex; align-items: center; gap: 14px; margin: 12px 0 10px; flex-wrap: wrap; }
  .tabs { display: inline-flex; background: #EDEAE3; border-radius: 999px; padding: 3px; }
  .tabs button { border: 0; background: transparent; font-size: 12.5px; font-weight: 700; padding: 7px 16px; border-radius: 999px; cursor: pointer; color: #6A7286; }
  .tabs button.on { background: #FFFFFF; color: #1B1F2A; box-shadow: 0 1px 2px rgba(0,0,0,.08); }
  .prog { display: flex; align-items: center; gap: 10px; margin-left: auto; }
  .pbar { width: 180px; height: 8px; background: #E7E2D9; border-radius: 999px; overflow: hidden; }
  .pfill { height: 100%; width: 0%; background: #16A34A; border-radius: 999px; transition: width .2s; }
  .ptext { font-family: 'Space Mono', Consolas, monospace; font-size: 11px; color: #4B5262; }
  .ghost { border: 1px solid #DCD6CB; background: #FFFFFF; border-radius: 999px; font-size: 11px; font-weight: 600; color: #6A7286; padding: 6px 11px; cursor: pointer; }
  .ghost:hover { color: #1B1F2A; }
  .legend { display: flex; gap: 7px; margin: 2px 0 14px; flex-wrap: wrap; align-items: center; }
  .lg { font-size: 11px; font-weight: 700; padding: 5px 12px; border-radius: 999px; letter-spacing: 0.2px; }
  .hint { font-size: 11px; color: #A3A9B8; margin-left: 4px; }
  /* rail */
  .rail { display: grid; grid-template-columns: repeat(14, 1fr); gap: 6px; margin-bottom: 16px; }
  .rl { background: #FFFFFF; border: 1px solid #E6E1D8; border-radius: 10px; padding: 6px 4px 5px; text-align: center; cursor: pointer; }
  .rl:hover { border-color: #B9BFCC; }
  .rl.msrl { background: #FEF3C7; border-color: #F2D183; }
  .rw { font-family: 'Space Mono', Consolas, monospace; font-size: 11px; font-weight: 700; color: #4B5262; }
  .rdt { font-family: 'Space Mono', Consolas, monospace; font-size: 9px; color: #8A91A0; margin-top: 1px; }
  .rd { font-size: 10px; color: #92400E; line-height: 1.2; margin-top: 1px; }
  /* board */
  .board { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; align-items: stretch; }
  .s { background: #FFFFFF; border: 1px solid #E6E1D8; border-radius: 16px; padding: 14px 14px 12px; scroll-margin-top: 14px; }
  .s-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; gap: 8px; }
  .s-left { display: flex; align-items: baseline; gap: 8px; }
  .s-id { font-family: 'Space Mono', Consolas, monospace; font-size: 19px; font-weight: 700; color: #1B1F2A; }
  .s-date { font-family: 'Space Mono', Consolas, monospace; font-size: 10.5px; color: #8A91A0; }
  .s-right { display: flex; align-items: center; gap: 6px; }
  .s-count { font-family: 'Space Mono', Consolas, monospace; font-size: 9.5px; color: #8A91A0; }
  .ms { font-size: 10px; font-weight: 700; padding: 3px 9px; border-radius: 999px; background: #FEF3C7; color: #92400E; white-space: nowrap; }
  .goal-label { font-family: 'Space Mono', Consolas, monospace; font-size: 9px; font-weight: 700; letter-spacing: 1.5px; color: #A3A9B8; margin-bottom: 2px; }
  .goal { font-size: 15px; font-weight: 600; line-height: 1.32; color: #1B1F2A; margin-bottom: 10px; }
  .task { display: flex; gap: 8px; align-items: stretch; border: 1px solid #EDE8DF; border-radius: 9px; padding: 6px 8px; margin-bottom: 6px; background: #FCFBF8; }
  .bar { width: 3px; border-radius: 2px; flex: none; }
  .tbody { flex: 1; min-width: 0; }
  .trow { display: flex; justify-content: space-between; align-items: center; gap: 6px; margin-bottom: 2px; }
  .tmeta { font-family: 'Space Mono', Consolas, monospace; font-size: 8.5px; font-weight: 700; letter-spacing: 0.6px; }
  .tt { font-size: 11.5px; line-height: 1.32; color: #2C3242; }
  .st { border: 0; border-radius: 999px; font-family: 'Space Mono', Consolas, monospace; font-size: 8px; font-weight: 700; letter-spacing: 0.5px; padding: 3px 7px; cursor: pointer; white-space: nowrap; }
  .st-todo { background: #EEF0F4; color: #6A7286; }
  .st-doing { background: #E0E7FF; color: #4338CA; }
  .st-review { background: #FDF1DF; color: #B45309; }
  .st-done { background: #E6F5EC; color: #15803D; }
  .is-done .tt, .fcard.is-done .ftx { color: #9AA1B1; text-decoration: line-through; }
  .done { border-top: 1px dashed #E3DED4; margin-top: 4px; padding-top: 7px; font-size: 10.5px; color: #8A91A0; line-height: 1.35; }
  /* flow */
  .rows { display: flex; flex-direction: column; gap: 10px; }
  .row { display: flex; gap: 14px; align-items: stretch; background: #FFFFFF; border: 1px solid #E6E1D8; border-radius: 16px; padding: 12px 14px; scroll-margin-top: 14px; }
  .lead { width: 262px; flex: none; }
  .lead-top { display: flex; align-items: baseline; gap: 8px; }
  .sid { font-family: 'Space Mono', Consolas, monospace; font-size: 21px; font-weight: 700; color: #1B1F2A; }
  .sdate { font-family: 'Space Mono', Consolas, monospace; font-size: 10.5px; color: #8A91A0; }
  .lead .ms { display: inline-block; margin-top: 6px; }
  .lead .goal { font-size: 13.5px; margin-top: 8px; }
  .stages { flex: 1; display: grid; gap: 8px; min-width: 0; }
  .col { border-left: 1px solid #EFEAE1; padding-left: 8px; min-width: 0; }
  .col:first-child { border-left: none; padding-left: 0; }
  .ch { margin-bottom: 6px; }
  .chip { font-family: 'Space Mono', Consolas, monospace; font-size: 9px; font-weight: 700; letter-spacing: 1px; padding: 3px 8px; border-radius: 999px; }
  .fcard { border: 1px solid #EDE8DF; border-radius: 8px; padding: 5px 7px; margin-bottom: 5px; background: #FCFBF8; }
  .ftop { display: flex; justify-content: space-between; align-items: center; gap: 5px; margin-bottom: 2px; }
  .ftm { font-family: 'Space Mono', Consolas, monospace; font-size: 8.5px; font-weight: 700; }
  .ftx { font-size: 10.5px; line-height: 1.3; color: #2C3242; }
  .dod { display: flex; gap: 6px; margin-top: 5px; flex-wrap: wrap; }
  .di { display: inline-flex; align-items: center; gap: 3px; border: 0; background: transparent; padding: 0; cursor: pointer; }
  .cb { width: 9px; height: 9px; border: 1px solid #B4BAC8; border-radius: 2px; display: inline-flex; align-items: center; justify-content: center; font-size: 7px; line-height: 1; color: #FFFFFF; background: transparent; }
  .di.on .cb { background: #16A34A; border-color: #16A34A; }
  .dl { font-family: 'Space Mono', Consolas, monospace; font-size: 7.5px; color: #8A91A0; }
  .di.on .dl { color: #15803D; }
  .empty { height: 30px; text-align: center; color: #C2C8D4; font-size: 13px; padding-top: 4px; }
  /* task detail page */
  #view-task:not([hidden]) { display: flex; justify-content: center; }
  .detail { width: 100%; max-width: 860px; background: #FFFFFF; border: 1px solid #E6E1D8; border-radius: 18px; padding: 22px 26px 22px; }
  .dtop { display: flex; align-items: center; gap: 12px; margin-bottom: 14px; }
  .crumb { font-family: 'Space Mono', Consolas, monospace; font-size: 10.5px; color: #8A91A0; letter-spacing: 0.6px; text-transform: uppercase; }
  .dtop .st { margin-left: auto; }
  .dkicker { font-family: 'Space Mono', Consolas, monospace; font-size: 10.5px; font-weight: 700; letter-spacing: 1.4px; color: #A3A9B8; margin-bottom: 4px; }
  .dtitle { font-size: 24px; font-weight: 800; line-height: 1.22; letter-spacing: -0.4px; margin: 0 0 8px; color: #1B1F2A; }
  .dgoal { font-size: 13px; color: #6A7286; line-height: 1.45; margin-bottom: 14px; }
  .dgoal b { color: #3A4152; font-weight: 700; }
  .dwhat { font-size: 13.5px; line-height: 1.5; color: #2C3242; background: #F8F6F1; border: 1px solid #EDE8DF; border-radius: 10px; padding: 10px 12px; margin-bottom: 16px; }
  .dsec { font-family: 'Space Mono', Consolas, monospace; font-size: 10px; font-weight: 700; letter-spacing: 1.6px; color: #A3A9B8; margin: 0 0 6px; }
  .steps { list-style: none; margin: 0 0 16px; padding: 0; }
  .step { display: flex; gap: 10px; align-items: flex-start; border-bottom: 1px solid #F0ECE4; padding: 9px 0; }
  .step:last-child { border-bottom: 0; }
  .step .sb { border: 0; background: transparent; padding: 0; cursor: pointer; flex: none; margin-top: 1px; }
  .step .num { font-family: 'Space Mono', Consolas, monospace; font-size: 11px; font-weight: 700; color: #4F46E5; width: 20px; text-align: right; flex: none; padding-top: 1px; }
  .sbody { flex: 1; min-width: 0; }
  .stx { font-size: 13px; line-height: 1.5; color: #2C3242; }
  .step.on .stx { color: #9AA1B1; text-decoration: line-through; }
  .cmd { font-family: 'Space Mono', Consolas, monospace; font-size: 11px; background: #F3F1EC; border-radius: 6px; padding: 5px 8px; margin-top: 4px; color: #2C3242; white-space: pre-wrap; word-break: break-word; }
  .callout { background: #FEF9E7; border: 1px solid #F2D183; border-radius: 10px; padding: 10px 12px; font-size: 12.5px; line-height: 1.45; color: #6B4A0B; margin-bottom: 12px; }
  .callout b { font-weight: 700; }
  .dodline { display: flex; gap: 6px; align-items: center; flex-wrap: wrap; margin-bottom: 4px; }
  .dodlbl { font-family: 'Space Mono', Consolas, monospace; font-size: 9.5px; font-weight: 700; letter-spacing: 1px; color: #A3A9B8; margin-right: 2px; }
  .dodchip { font-family: 'Space Mono', Consolas, monospace; font-size: 9px; color: #6A7286; background: #F1EFEA; border-radius: 999px; padding: 3px 8px; }
  .stx code, .dwhat code { font-family: 'Space Mono', Consolas, monospace; font-size: 11.5px; background: #F1EFEA; border-radius: 4px; padding: 1px 4px; color: #3A2E6E; }
  .task, .fcard { cursor: pointer; }
  .foot { margin-top: 16px; font-family: 'Space Mono', Consolas, monospace; font-size: 9.5px; color: #A3A9B8; }
  .foot b { color: #6A7286; font-weight: 700; }
  .chk { display: inline-block; }
  @media (max-width: 1150px) { .board { grid-template-columns: repeat(2, 1fr); } }
  @media (max-width: 820px) {
    .page { padding: 20px 16px; }
    .board { grid-template-columns: 1fr; }
    .rail { grid-template-columns: repeat(7, 1fr); }
    .row { flex-direction: column; }
    .lead { width: auto; }
    h1 { font-size: 34px; }
  }
  @media print {
    .toolbar { display: none; }
    body { background: #FFFFFF; }
    .page { padding: 12px; }
    .board { grid-template-columns: repeat(3, 1fr); }
  }
  button:focus-visible { outline: 2px solid #4F46E5; outline-offset: 2px; }
  .s, .row, .rl { transition: border-color .15s, background .15s; }
  .s.flash, .row.flash { border-color: #4F46E5; box-shadow: 0 0 0 2px #4F46E533; }
</style>
</head>
<body>
<div class="page">
  <header class="hero">
    <div>
      <div class="kicker">study-superpowers · study pet</div>
      <h1>14-Week Roadmap</h1>
      <p class="sub">14 sprints × 1 week &nbsp;·&nbsp; 29 Dec 2026 → 5 Apr 2027 &nbsp;·&nbsp; launch = tagged release v0.2.0 &nbsp;·&nbsp; 43 tasks · 4 milestones</p>
    </div>
    <div class="brand">__PIX__
      <div><div class="brand-name">Study Pet</div><div class="brand-sub">desktop companion</div></div>
    </div>
  </header>

  <div class="toolbar">
    <div class="tabs" role="tablist" aria-label="View">
      <button role="tab" id="tab-board" class="on" data-view="board">Board</button>
      <button role="tab" id="tab-flow" data-view="flow">Sprint Flow</button>
    </div>
    <div class="prog">
      <div class="pbar" aria-hidden="true"><div class="pfill" id="pfill"></div></div>
      <span class="ptext" id="ptext">0 / 43 done</span>
    </div>
    <button class="ghost" id="reset" title="Clear all statuses and checkboxes">Reset progress</button>
  </div>

  <div class="legend" id="legend"></div>

  <div id="view-board">
    <div class="rail" id="rail"></div>
    <main class="board" id="board"></main>
  </div>
  <div id="view-flow" hidden>
    <section class="rows" id="rows"></section>
  </div>
  <div id="view-task" hidden></div>

  <div class="foot">PLAN · docs/superpowers/plans/2026-12-29-study-pet-plan.md &nbsp;·&nbsp; DESIGN · docs/superpowers/specs/2026-12-29-study-pet-design.md &nbsp;·&nbsp; progress is saved in this browser (localStorage)</div>
</div>

<script>
const DATA = __DATA__;
const KEY = "study-pet-roadmap-v1";
const ORDER = ["todo", "doing", "review", "done"];
const LABEL = { todo: "TO DO", doing: "DOING", review: "REVIEW", done: "DONE" };
let ST = {};
try { ST = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { ST = {}; }
function ts(id) { const t = ST[id] || (ST[id] = { status: "todo", dod: {} }); if (!t.dod) t.dod = {}; if (!t.steps) t.steps = {}; return t; }
function save() { try { localStorage.setItem(KEY, JSON.stringify(ST)); } catch (e) {} }
function esc(s) { return String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","'":"&#39;"}[c])); }
function md(s) { return esc(s).replace(/`([^`]+)`/g, "<code>$1</code>"); }
const byId = {}; DATA.tasks.forEach(t => byId[t.id] = t);
const bySprint = {}; DATA.tasks.forEach(t => { (bySprint[t.sprint] = bySprint[t.sprint] || []).push(t); });

function statusChip(id) {
  const s = ts(id).status;
  return `<button class="st st-${s}" data-act="status" data-id="${id}" title="Click to change status">${LABEL[s]}</button>`;
}

function renderRail() {
  document.getElementById("rail").innerHTML = DATA.sprints.map(sp => `
    <button class="rl${sp.ms ? " msrl" : ""}" data-act="jump" data-sprint="${sp.id}" title="Jump to S${sp.id}">
      <div class="rw">W${sp.id}</div><div class="rdt">${sp.w}</div>${sp.ms ? '<div class="rd">&#9670;</div>' : ""}
    </button>`).join("");
}

function renderBoard() {
  document.getElementById("board").innerHTML = DATA.sprints.map(sp => {
    const ts_ = bySprint[sp.id] || [];
    const doneN = ts_.filter(t => ts(t.id).status === "done").length;
    const rows = ts_.map(t => {
      const c = DATA.phaseColor[t.phase]; const s = ts(t.id).status;
      return `<div class="task${s === "done" ? " is-done" : ""}" data-id="${t.id}">
              <div class="bar" style="background:${c}"></div>
        <div class="tbody">
          <div class="trow"><span class="tmeta" style="color:${c}">${t.id} · ${t.phase.toUpperCase()}</span>${statusChip(t.id)}</div>
          <div class="tt">${esc(t.text)}</div>
        </div></div>`;
    }).join("");
    return `<article class="s" data-sprint="${sp.id}">
      <div class="s-top">
        <div class="s-left"><span class="s-id">S${sp.id}</span><span class="s-date">${sp.dates}</span></div>
        <div class="s-right"><span class="s-count">${doneN}/${ts_.length}</span>${sp.ms ? `<span class="ms">&#9670; ${esc(sp.ms)}</span>` : ""}</div>
      </div>
      <div class="goal-label">GOAL</div>
      <div class="goal">${esc(sp.goal)}</div>
      <div class="tasks">${rows}</div>
      <div class="done">Done when · ${esc(sp.done)}</div>
    </article>`;
  }).join("");
}

function flowCard(t) {
  const c = DATA.phaseColor[t.phase]; const s = ts(t.id); const st = s.status;
  const dod = (DATA.dod[t.phase] || []).map(k => {
    const on = !!s.dod[k];
    return `<button class="di${on ? " on" : ""}" data-act="dod" data-id="${t.id}" data-k="${k}" aria-pressed="${on}">
      <span class="cb">${on ? "✓" : ""}</span><span class="dl">${k}</span></button>`;
  }).join("");
  return `<div class="fcard${st === "done" ? " is-done" : ""}" data-id="${t.id}">
    <div class="ftop"><span class="ftm" style="color:${c}">${t.id}</span>${statusChip(t.id)}</div>
    <div class="ftx">${esc(t.text)}</div>
    <div class="dod">${dod}</div>
  </div>`;
}

function renderFlow() {
  document.getElementById("rows").innerHTML = DATA.sprints.map(sp => {
    const ts_ = bySprint[sp.id] || [];
    const cols = ["Plan", "Design", "Develop", "Test", "Review"];
    if (ts_.some(t => t.phase === "Launch")) cols.push("Launch");
    const stages = cols.map(ph => {
      const items = ts_.filter(t => t.phase === ph);
      const body = items.length ? items.map(flowCard).join("") : '<div class="empty">—</div>';
      return `<div class="col"><div class="ch"><span class="chip" style="color:${DATA.phaseColor[ph]};background:${DATA.phaseColor[ph]}1A">${ph.toUpperCase()}</span></div>${body}</div>`;
    }).join("");
    return `<article class="row" data-sprint="${sp.id}">
      <div class="lead">
        <div class="lead-top"><span class="sid">S${sp.id}</span><span class="sdate">${sp.dates}</span></div>
        ${sp.ms ? `<div class="ms">&#9670; ${esc(sp.ms)}</div>` : ""}
        <div class="goal">${esc(sp.goal)}</div>
      </div>
      <div class="stages" style="grid-template-columns:repeat(${cols.length},1fr)">${stages}</div>
    </article>`;
  }).join("");
}

function updateProgress() {
  const total = DATA.tasks.length;
  const done = DATA.tasks.filter(t => ts(t.id).status === "done").length;
  const doing = DATA.tasks.filter(t => ts(t.id).status === "doing").length;
  const review = DATA.tasks.filter(t => ts(t.id).status === "review").length;
  document.getElementById("pfill").style.width = (done / total * 100).toFixed(1) + "%";
  document.getElementById("ptext").textContent = `${done} / ${total} done`;
  document.getElementById("ptext").title = `${done} done · ${review} in review · ${doing} doing`;
}

function renderLegend() {
  const items = DATA.phases.map(p => `<span class="lg" style="color:${DATA.phaseColor[p]};background:${DATA.phaseColor[p]}1A">${p}</span>`).join("");
  const ms = `<span class="lg" style="color:#92400E;background:#FEF3C7">Milestone</span>`;
  document.getElementById("legend").innerHTML = items + ms + '<span class="hint">Click a task card for its step-by-step guide · click the status chip to cycle TO DO → DOING → REVIEW → DONE</span>';
}

function renderAll() { renderRail(); renderBoard(); renderFlow(); updateProgress(); }

let view = "board";      // board | flow | task
let lastList = "board";
let currentTask = null;

function showView(v) {
  view = v;
  document.getElementById("view-board").hidden = v !== "board";
  document.getElementById("view-flow").hidden = v !== "flow";
  document.getElementById("view-task").hidden = v !== "task";
  if (v === "board" || v === "flow") lastList = v;
  const tabView = v === "task" ? lastList : v;
  document.querySelectorAll(".tabs button").forEach(b => b.classList.toggle("on", b.dataset.view === tabView));
}

function renderTask(id) {
  const t = byId[id]; if (!t) return;
  const sp = DATA.sprints[t.sprint - 1];
  const g = (DATA.guides || {})[id] || {};
  const s = ts(id);
  const steps = (g.steps || []);
  const stepsHtml = steps.map((raw, i) => {
    const st = (typeof raw === "string") ? { t: raw } : raw;
    const on = !!(s.steps && s.steps[i]);
    return `<li class="step${on ? " on" : ""}">
      <button class="sb" data-act="step" data-id="${id}" data-i="${i}" aria-pressed="${on}" title="Tick this step"><span class="cb">${on ? "✓" : ""}</span></button>
      <span class="num">${i + 1}.</span>
      <div class="sbody"><div class="stx">${md(st.t)}</div>${st.cmd ? `<div class="cmd">${esc(st.cmd)}</div>` : ""}</div>
    </li>`;
  }).join("");
  const dod = (DATA.dod[t.phase] || []).map(k => `<span class="dodchip">${k}</span>`).join("");
  document.getElementById("view-task").innerHTML = `<div class="detail">
    <div class="dtop">
      <button class="ghost" data-act="back">← Back to ${lastList === "flow" ? "Sprint Flow" : "Board"}</button>
      <span class="crumb">S${t.sprint} · ${sp.dates}</span>
      ${statusChip(id)}
    </div>
    <div class="dkicker">TASK ${t.id} · ${t.phase.toUpperCase()}</div>
    <h2 class="dtitle">${esc(t.text)}</h2>
    <div class="dgoal"><b>Sprint goal</b> — ${esc(sp.goal)}</div>
    ${g.what ? `<div class="dwhat">${md(g.what)}</div>` : ""}
    <div class="dsec">STEP BY STEP</div>
    <ol class="steps">${stepsHtml || '<li class="step"><div class="sbody"><div class="stx">Tiada panduan lagi untuk task ni.</div></div></li>'}</ol>
    <div class="callout"><b>Done when</b> · ${esc(sp.done)}</div>
    <div class="dodline"><span class="dodlbl">DoD</span>${dod}</div>
  </div>`;
}

function route() {
  const h = location.hash.replace(/^#/, "");
  if (h.indexOf("task-") === 0) {
    const id = h.slice(5);
    if (byId[id]) { currentTask = id; renderTask(id); showView("task"); return; }
  }
  currentTask = null;
  if (h === "flow") showView("flow"); else showView("board");
}

document.addEventListener("click", e => {
  const el = e.target.closest("[data-act]");
  if (el) {
    const act = el.dataset.act, id = el.dataset.id;
    if (act === "status") {
      const t = ts(id); t.status = ORDER[(ORDER.indexOf(t.status) + 1) % ORDER.length]; save();
      renderAll(); if (view === "task" && currentTask) renderTask(currentTask);
      const b = document.querySelector(`[data-act="status"][data-id="${id}"]`); if (b) b.focus();
    } else if (act === "dod") {
      const t = ts(id); t.dod[el.dataset.k] = !t.dod[el.dataset.k]; save(); renderAll();
    } else if (act === "step") {
      const t = ts(id); const i = el.dataset.i; t.steps[i] = !t.steps[i]; save();
      renderTask(id);
      const nb = document.querySelector(`[data-act="step"][data-id="${id}"][data-i="${i}"]`); if (nb) nb.focus();
    } else if (act === "back") {
      location.hash = lastList;
    } else if (act === "jump") {
      const sp = el.dataset.sprint;
      const target = (document.getElementById("view-flow").hidden ? document.getElementById("board") : document.getElementById("rows"))
        .querySelector(`[data-sprint="${sp}"]`);
      if (target) { target.scrollIntoView({ behavior: "smooth", block: "start" }); target.classList.add("flash"); setTimeout(() => target.classList.remove("flash"), 1200); }
    }
    return;
  }
  const card = e.target.closest("[data-id]");
  if (card && (card.classList.contains("task") || card.classList.contains("fcard"))) {
    location.hash = "task-" + card.dataset.id; return;
  }
  const tab = e.target.closest("[data-view]");
  if (tab) { location.hash = tab.dataset.view; return; }
  if (e.target.id === "reset") {
    if (confirm("Reset all statuses, DoD checkboxes and step ticks?")) { ST = {}; save(); renderAll(); if (view === "task") renderTask(currentTask); }
  }
});

window.addEventListener("hashchange", route);

renderLegend();
renderAll();
route();
</script>
</body>
</html>
"""

HTML = HTML.replace("__PIX__", PIX).replace("__DATA__", json.dumps(data, ensure_ascii=False))

out = r"C:\Users\AHMAD ADAM HAKIMI\AppData\Local\hermes\cache\scratch\study-pet-tracker.html"
open(out, "w", encoding="utf-8").write(HTML)
print("wrote", out, len(HTML), "bytes")
