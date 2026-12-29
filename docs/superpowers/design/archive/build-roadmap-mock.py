# Generate the Study Pet roadmap mockup HTML (sprint board)
import html
from datetime import date, timedelta

START = date(2026, 12, 29)

def sd(i):
    s = START + timedelta(days=7 * (i - 1))
    return s, s + timedelta(days=6)

PHASE = {
    "Plan": ("#4F46E5", "#EEF0FE"),
    "Design": ("#0891B2", "#E0F5FA"),
    "Develop": ("#16A34A", "#E6F5EC"),
    "Test": ("#D97706", "#FDF1DF"),
    "Review": ("#7C3AED", "#F1EAFE"),
    "Launch": ("#DC2626", "#FDE8E8"),
}

TASKS = {
    1: [("1.1", "Plan", "Spike UI stack A (PySide6): transparent window, sprite, bubble + 4 buttons"),
        ("1.2", "Plan", "Spike UI stack B (Go + Wails) — same acceptance"),
        ("1.3", "Plan", "Spike UI stack C (Flutter Windows) — same acceptance"),
        ("1.4", "Plan", "Bridge probe: on_skill_lifecycle, quiz block out, inject_message answer in"),
        ("1.5", "Plan", "Comparison table + stack decision; update design doc")],
    2: [("2.1", "Develop", "State module + tests (state.json: last_study_date, streak, mood, asleep)"),
        ("2.2", "Develop", "Bridge HTTP server (GET /state, POST /answer) + tests"),
        ("2.3", "Develop", "Wire bridge start into plugin register; fail open on port clash")],
    3: [("3.1", "Design", "Quiz block schema + parse/strip tests"),
        ("3.2", "Develop", "active-recall skill: emit quiz block, every question a 4-option MCQ"),
        ("3.3", "Develop", "pre_llm_call pet note · post_llm_call extract · inject_message answer"),
        ("3.4", "Test", "Round-trip test with fake pet (curl)")],
    4: [("4.1", "Develop", "Pet window: frameless, transparent, always-on-top, draggable"),
        ("4.2", "Develop", "Placeholder sprite + tray icon (show/hide/quit)"),
        ("4.3", "Develop", "Start with Windows")],
    5: [("5.1", "Develop", "Poll /state; speech bubble with question + 4 buttons"),
        ("5.2", "Develop", "Click → POST /answer; ignore double-click"),
        ("5.3", "Test", "Test: click reaches bridge, session receives answer")],
    6: [("6.1", "Test", "End-to-end quiz loop: question → click → mark → next question"),
        ("6.2", "Test", "Fix defects; record demo run")],
    7: [("7.1", "Design", "Design mood sprites (idle / happy / sad) + bubble look"),
        ("7.2", "Develop", "Mood set on answer; reset to neutral at new session"),
        ("7.3", "Test", "Test: right → happy, wrong → sad, chat answer follows marking")],
    8: [("8.1", "Develop", "Wake on on_skill_lifecycle; update last_study_date + streak"),
        ("8.2", "Develop", "Asleep → waking → idle transition"),
        ("8.3", "Test", "Test: skill load wakes a sleeping pet")],
    9: [("9.1", "Develop", "Sleep rule (3 days without study) + streak counting"),
        ("9.2", "Test", "Fake-date tests: sleep boundaries, streak reset"),
        ("9.3", "Develop", "Asleep state shown on screen at startup")],
    10: [("10.1", "Develop", "Dismiss / 60 s timeout → question back to chat"),
         ("10.2", "Test", "Pet absent / dead / port taken → chat works (regression tests)"),
         ("10.3", "Develop", "Chat-typed answer counts; new session takes over"),
         ("10.4", "Test", "Fallback tests + full test suite")],
    11: [("11.1", "Develop", "Sprite animation + bubble styling"),
         ("11.2", "Develop", "Remember window position; settings (port, sleep days)")],
    12: [("12.1", "Develop", "README section: install, run, troubleshoot"),
         ("12.2", "Develop", "Declare pet-app install step in plugin docs"),
         ("12.3", "Test", "Clean-profile install test")],
    13: [("13.1", "Review", "Code review pass + fixes"),
         ("13.2", "Test", "QA checklist against M1 goals")],
    14: [("14.1", "Launch", "Bump version 0.2.0; tag v0.2.0"),
         ("14.2", "Launch", "Release notes + demo GIF"),
         ("14.3", "Launch", "Announce; merge design + plan PRs")],
}

SPRINT = {
    1: ("Research & stack decision", "Pick the pet's UI stack with evidence.",
        "Chosen stack's spike opens on the desktop: transparent, always-on-top, buttons clickable; decision written", "Stack decided"),
    2: ("Bridge skeleton", "A local server and state file the pet can talk to.",
        "curl 127.0.0.1:8765/state returns JSON after a Hermes start", None),
    3: ("Quiz exchange", "A question travels agent → pet, and the clicked answer travels back.",
        "active-recall emits the block; state holds pending_question; curl answer → agent gets 'Jawapan: b'", None),
    4: ("Pet window", "A transparent, always-on-top pet window that lives on the desktop.",
        "Window sits on the desktop, draggable, above other windows; tray works", None),
    5: ("Pet ↔ bridge", "The pet shows the live question and posts the click.",
        "Stubbed question appears on the pet; a click returns 200", None),
    6: ("End-to-end quiz loop", "A whole quiz runs by clicking the pet — start to finish.",
        "5 questions answered by clicking straight through, agent marks each", "Quiz loop live"),
    7: ("Mood", "The pet visibly reacts to right and wrong answers.",
        "Answering right/wrong visibly changes the pet; chat answer follows the agent's marking", None),
    8: ("Wake", "Starting a study session wakes the pet.",
        "A skill load wakes the pet within a second", None),
    9: ("Sleep & streak", "The pet sleeps after 3 quiet days; the streak is counted.",
        "Fake-date tests pass; pet visibly asleep after 3 quiet days", None),
    10: ("Fail-open fallbacks", "The pet can break without breaking the study session.",
         "Killing the pet mid-question leaves the session usable; all fallback tests pass", "M1 feature-complete"),
    11: ("Polish", "A pet that feels good to live with every day.",
         "Restart keeps position; settings take effect", None),
    12: ("Docs & install", "A stranger can install it from the README alone.",
         "A fresh profile gets a working pet following the README only", None),
    13: ("Review & QA", "Prove M1 works — review, fix, check every goal.",
         "QA checklist all ticked or explicitly deferred; test suite green", None),
    14: ("Launch", "v0.2.0 tagged and released.",
         "Tagged release installs on a clean profile and the demo runs", "LAUNCH · v0.2.0"),
}

LEGEND = [("Plan", "#4F46E5", "#EEF0FE"), ("Design", "#0891B2", "#E0F5FA"),
          ("Develop", "#16A34A", "#E6F5EC"), ("Test", "#D97706", "#FDF1DF"),
          ("Review", "#7C3AED", "#F1EAFE"), ("Launch", "#DC2626", "#FDE8E8"),
          ("Milestone", "#92400E", "#FEF3C7")]

# ---- pixel cat mascot (inline svg, pixel grid) -------------------------------
PIX = """
<svg class="mascot" width="58" height="58" viewBox="0 0 58 58" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="58" height="58" rx="14" fill="#EEF0FE"/>
  <!-- ears -->
  <rect x="14" y="10" width="6" height="6" fill="#4F46E5"/>
  <rect x="20" y="14" width="6" height="6" fill="#4F46E5"/>
  <rect x="38" y="10" width="6" height="6" fill="#4F46E5"/>
  <rect x="32" y="14" width="6" height="6" fill="#4F46E5"/>
  <!-- head -->
  <rect x="14" y="20" width="30" height="24" fill="#4F46E5"/>
  <rect x="20" y="14" width="18" height="6" fill="#4F46E5"/>
  <rect x="14" y="44" width="30" height="6" fill="#4F46E5"/>
  <!-- eyes -->
  <rect x="20" y="28" width="4" height="6" fill="#FFFFFF"/>
  <rect x="34" y="28" width="4" height="6" fill="#FFFFFF"/>
  <!-- cheeks -->
  <rect x="16" y="36" width="4" height="2" fill="#F9A8D4"/>
  <rect x="38" y="36" width="4" height="2" fill="#F9A8D4"/>
  <!-- mouth -->
  <rect x="26" y="38" width="6" height="2" fill="#FFFFFF"/>
</svg>
"""

cards = []
for i in range(1, 15):
    theme, goal, done, ms = SPRINT[i]
    s, e = sd(i)
    if s.year != e.year:
        dstr = f"{s.day} {s.strftime('%b %Y')} – {e.day} {e.strftime('%b %Y')}"
    elif s.month == e.month:
        dstr = f"{s.day}–{e.day} {e.strftime('%b')}"
    else:
        dstr = f"{s.day} {s.strftime('%b')} – {e.day} {e.strftime('%b')}"
    tasks_html = []
    for tid, phase, text in TASKS[i]:
        col, tint = PHASE[phase]
        tasks_html.append(
            f'<div class="task"><div class="bar" style="background:{col}"></div>'
            f'<div class="tbody"><div class="tmeta" style="color:{col}">{tid} · {phase.upper()}</div>'
            f'<div class="tt">{html.escape(text)}</div></div></div>'
        )
    ms_html = f'<div class="ms"><span>&#9670;</span> {html.escape(ms)}</div>' if ms else ''
    cards.append(f'''
      <article class="s">
        <div class="s-top">
          <div class="s-left"><span class="s-id">S{ i }</span><span class="s-date">{dstr}</span></div>
          {ms_html}
        </div>
        <div class="goal-label">GOAL</div>
        <div class="goal">{html.escape(goal)}</div>
        <div class="tasks">{''.join(tasks_html)}</div>
        <div class="done">Done when · {html.escape(done)}</div>
      </article>''')

rail = []
for i in range(1, 15):
    s, e = sd(i)
    ms = SPRINT[i][3]
    cls = "rl msrl" if ms else "rl"
    diamond = '<div class="rd">&#9670;</div>' if ms else ''
    rail.append(f'<div class="{cls}"><div class="rw">W{i}</div><div class="rdt">{s.strftime("%d/%m")}</div>{diamond}</div>')

legend_html = ''.join(
    f'<div class="lg" style="color:{col};background:{tint}">{name}</div>' for name, col, tint in LEGEND
)

HTML = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Study Pet — 14-Week Sprint Board</title>
<style>
  * {{ box-sizing: border-box; }}
  html, body {{ margin:0; padding:0; background:#F7F5F1; overflow-x:hidden; }}
  body {{ font-family: Inter, sans-serif; color:#1F2430; -webkit-font-smoothing: antialiased; }}
  .page {{ width:100%; padding: 30px 40px 26px; }}
  .hero {{ display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:14px; }}
  .kicker {{ font-family: 'Space Mono', monospace; font-size:11px; font-weight:700; letter-spacing:2.4px; color:#8A91A0; text-transform:uppercase; margin-bottom:6px; }}
  h1 {{ font-size:46px; font-weight:800; letter-spacing:-1.2px; line-height:1.05; margin:0 0 8px; color:#1B1F2A; }}
  .sub {{ font-size:14px; color:#6A7286; margin:0; line-height:1.5; }}
  .sub b {{ color:#3A4152; font-weight:700; }}
  .brand {{ display:flex; align-items:center; gap:12px; padding-top:4px; }}
  .brand-name {{ font-size:15px; font-weight:700; }}
  .brand-sub {{ font-size:11px; color:#8A91A0; margin-top:2px; }}
  .legend {{ display:flex; gap:7px; margin: 10px 0 16px; }}
  .lg {{ font-size:11px; font-weight:700; padding:5px 12px; border-radius:999px; letter-spacing:0.2px; }}
  .rail {{ display:grid; grid-template-columns: repeat(14, 1fr); gap:6px; margin-bottom:18px; }}
  .rl {{ background:#FFFFFF; border:1px solid #E6E1D8; border-radius:10px; padding:6px 4px 5px; text-align:center; }}
  .msrl {{ background:#FEF3C7; border-color:#F2D183; }}
  .rw {{ font-family:'Space Mono', monospace; font-size:11px; font-weight:700; color:#4B5262; }}
  .rdt {{ font-family:'Space Mono', monospace; font-size:9px; color:#8A91A0; margin-top:1px; }}
  .rd {{ font-size:10px; color:#92400E; line-height:1.2; margin-top:1px; }}
  .board {{ display:grid; grid-template-columns: repeat(3, 1fr); gap:16px; align-items:stretch; }}
  .s {{ background:#FFFFFF; border:1px solid #E6E1D8; border-radius:16px; padding:14px 14px 12px; }}
  .s-top {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; }}
  .s-left {{ display:flex; align-items:baseline; gap:8px; }}
  .s-id {{ font-family:'Space Mono', monospace; font-size:19px; font-weight:700; color:#1B1F2A; }}
  .s-date {{ font-family:'Space Mono', monospace; font-size:10.5px; color:#8A91A0; }}
  .ms {{ font-size:10px; font-weight:700; padding:3px 9px; border-radius:999px; background:#FEF3C7; color:#92400E; }}
  .goal-label {{ font-family:'Space Mono', monospace; font-size:9px; font-weight:700; letter-spacing:1.5px; color:#A3A9B8; margin-bottom:2px; }}
  .goal {{ font-size:15px; font-weight:600; line-height:1.32; color:#1B1F2A; margin-bottom:10px; }}
  .task {{ display:flex; gap:8px; align-items:stretch; border:1px solid #EDE8DF; border-radius:9px; padding:6px 8px; margin-bottom:6px; background:#FCFBF8; }}
  .bar {{ width:3px; border-radius:2px; }}
  .tmeta {{ font-family:'Space Mono', monospace; font-size:8.5px; font-weight:700; letter-spacing:0.6px; margin-bottom:1px; }}
  .tt {{ font-size:11.5px; line-height:1.32; color:#2C3242; }}
  .done {{ border-top:1px dashed #E3DED4; margin-top:4px; padding-top:7px; font-size:10.5px; color:#8A91A0; line-height:1.35; }}
  .done b {{ color:#4B5262; font-weight:700; }}
  .foot {{ margin-top:16px; font-family:'Space Mono', monospace; font-size:9.5px; color:#A3A9B8; }}
</style></head>
<body>
<div class="page">
  <header class="hero">
    <div>
      <div class="kicker">study-superpowers · study pet</div>
      <h1>14-Week Sprint Board</h1>
      <p class="sub">14 sprints × 1 week &nbsp;·&nbsp; 29 Dec 2026 → 5 Apr 2027 &nbsp;·&nbsp; launch = tagged release v0.2.0 &nbsp;·&nbsp; 43 tasks · 4 milestones</p>
    </div>
    <div class="brand">
      {PIX}
      <div><div class="brand-name">Study Pet</div><div class="brand-sub">desktop companion</div></div>
    </div>
  </header>
  <div class="legend">{legend_html}</div>
  <div class="rail">{''.join(rail)}</div>
  <main class="board">{''.join(cards)}</main>
  <div class="foot">PLAN · docs/superpowers/plans/2026-12-29-study-pet-plan.md · DESIGN · docs/superpowers/specs/2026-12-29-study-pet-design.md</div>
</div>
</body></html>
"""

out = r"C:\Users\AHMAD ADAM HAKIMI\AppData\Local\hermes\cache\scratch\study-pet-roadmap.html"
open(out, "w", encoding="utf-8").write(HTML)
print("wrote", out, len(HTML), "bytes")
