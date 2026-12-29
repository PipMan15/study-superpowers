# Generate the "Sprint Flow" mockup HTML (page 2: each sprint = one iteration, tasks in their stage columns)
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
    1: ("Pick the pet's UI stack with evidence.", "Stack decided"),
    2: ("A local server and state file the pet can talk to.", None),
    3: ("A question travels agent → pet, and the clicked answer travels back.", None),
    4: ("A transparent, always-on-top pet window that lives on the desktop.", None),
    5: ("The pet shows the live question and posts the click.", None),
    6: ("A whole quiz runs by clicking the pet — start to finish.", "Quiz loop live"),
    7: ("The pet visibly reacts to right and wrong answers.", None),
    8: ("Starting a study session wakes the pet.", None),
    9: ("The pet sleeps after 3 quiet days; the streak is counted.", None),
    10: ("The pet can break without breaking the study session.", "M1 feature-complete"),
    11: ("A pet that feels good to live with every day.", None),
    12: ("A stranger can install it from the README alone.", None),
    13: ("Prove M1 works — review, fix, check every goal.", None),
    14: ("v0.2.0 tagged and released.", "LAUNCH · v0.2.0"),
}

DOD = {
    "Plan": ["notes", "decision"],
    "Design": ["spec", "ok"],
    "Develop": ["code", "test", "commit"],
    "Test": ["passes"],
    "Review": ["reviewed"],
    "Launch": ["tag", "notes"],
}

LEGEND = [("Plan", "#4F46E5", "#EEF0FE"), ("Design", "#0891B2", "#E0F5FA"),
          ("Develop", "#16A34A", "#E6F5EC"), ("Test", "#D97706", "#FDF1DF"),
          ("Review", "#7C3AED", "#F1EAFE"), ("Launch", "#DC2626", "#FDE8E8")]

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

rows = []
for i in range(1, 15):
    goal, ms = SPRINT[i]
    s, e = sd(i)
    if s.year != e.year:
        dstr = f"{s.day} {s.strftime('%b %Y')} – {e.day} {e.strftime('%b %Y')}"
    elif s.month == e.month:
        dstr = f"{s.day}–{e.day} {e.strftime('%b')}"
    else:
        dstr = f"{s.day} {s.strftime('%b')} – {e.day} {e.strftime('%b')}"
    ms_html = f'<div class="ms"><span>&#9670;</span> {html.escape(ms)}</div>' if ms else ''
    by_phase = {}
    for tid, phase, text in TASKS[i]:
        by_phase.setdefault(phase, []).append((tid, text))
    cols = ["Plan", "Design", "Develop", "Test", "Review"]
    if "Launch" in by_phase:
        cols.append("Launch")
    stages = []
    for ph in cols:
        col, tint = PHASE[ph]
        items = by_phase.get(ph, [])
        if items:
            dod = ''.join(
                f'<span class="di"><span class="cb"></span><span class="dl">{d}</span></span>'
                for d in DOD[ph])
            body = ''.join(
                f'<div class="task"><div class="trow"><div class="tm" style="color:{col}">{tid}</div>'
                f'<div class="st">TO DO</div></div>'
                f'<div class="tx">{html.escape(text)}</div>'
                f'<div class="dod">{dod}</div></div>' for tid, text in items)
        else:
            body = '<div class="empty">—</div>'
        stages.append(
            f'<div class="col"><div class="ch"><span class="chip" style="color:{col};background:{tint}">{ph.upper()}</span></div>'
            f'{body}</div>')
    n = len(cols)
    rows.append(f'''
    <article class="row">
      <div class="lead">
        <div class="lead-top"><span class="sid">S{i}</span><span class="sdate">{dstr}</span></div>
        {ms_html}
        <div class="goal">{html.escape(goal)}</div>
      </div>
      <div class="stages" style="grid-template-columns: repeat({n}, 1fr)">{''.join(stages)}</div>
    </article>''')

legend_html = ''.join(
    f'<div class="lg" style="color:{col};background:{tint}">{name}</div>' for name, col, tint in LEGEND)

HTML = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Study Pet — Sprint Flow</title>
<style>
  * {{ box-sizing: border-box; }}
  html, body {{ margin:0; padding:0; background:#F7F5F1; overflow-x:hidden; }}
  body {{ font-family: Inter, sans-serif; color:#1F2430; -webkit-font-smoothing: antialiased; }}
  .page {{ width:100%; padding: 30px 40px 26px; }}
  .hero {{ display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:10px; }}
  .kicker {{ font-family:'Space Mono', monospace; font-size:11px; font-weight:700; letter-spacing:2.4px; color:#8A91A0; text-transform:uppercase; margin-bottom:6px; }}
  h1 {{ font-size:44px; font-weight:800; letter-spacing:-1.2px; line-height:1.05; margin:0 0 8px; color:#1B1F2A; }}
  .sub {{ font-size:14px; color:#6A7286; margin:0; line-height:1.5; }}
  .brand {{ display:flex; align-items:center; gap:12px; padding-top:4px; }}
  .brand-name {{ font-size:15px; font-weight:700; }}
  .brand-sub {{ font-size:11px; color:#8A91A0; margin-top:2px; }}
  .note {{ display:flex; justify-content:space-between; align-items:center; margin: 8px 0 14px; }}
  .legend {{ display:flex; gap:7px; }}
  .lg {{ font-size:11px; font-weight:700; padding:5px 12px; border-radius:999px; letter-spacing:0.2px; }}
  .hint {{ font-size:11.5px; color:#8A91A0; }}
  .rows {{ display:flex; flex-direction:column; gap:10px; }}
  .row {{ display:flex; gap:14px; align-items:stretch; background:#FFFFFF; border:1px solid #E6E1D8; border-radius:16px; padding:12px 14px; }}
  .lead {{ width:262px; flex:none; }}
  .lead-top {{ display:flex; align-items:baseline; gap:8px; }}
  .sid {{ font-family:'Space Mono', monospace; font-size:21px; font-weight:700; color:#1B1F2A; }}
  .sdate {{ font-family:'Space Mono', monospace; font-size:10.5px; color:#8A91A0; }}
  .ms {{ display:inline-block; font-size:10px; font-weight:700; padding:3px 9px; border-radius:999px; background:#FEF3C7; color:#92400E; margin-top:6px; }}
  .goal {{ font-size:13.5px; font-weight:600; line-height:1.32; color:#1B1F2A; margin-top:8px; }}
  .stages {{ flex:1; display:grid; gap:8px; }}
  .col {{ border-left:1px solid #EFEAE1; padding-left:8px; }}
  .col:first-child {{ border-left:none; padding-left:0; }}
  .ch {{ margin-bottom:6px; }}
  .chip {{ font-family:'Space Mono', monospace; font-size:9px; font-weight:700; letter-spacing:1px; padding:3px 8px; border-radius:999px; }}
  .task {{ border:1px solid #EDE8DF; border-radius:8px; padding:5px 7px; margin-bottom:5px; background:#FCFBF8; }}
  .trow {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:2px; }}
  .tm {{ font-family:'Space Mono', monospace; font-size:8.5px; font-weight:700; }}
  .st {{ font-family:'Space Mono', monospace; font-size:7.5px; font-weight:700; letter-spacing:0.6px; color:#7A8194; background:#EEF0F4; padding:2px 6px; border-radius:999px; }}
  .tx {{ font-size:10.5px; line-height:1.3; color:#2C3242; }}
  .dod {{ display:flex; gap:8px; margin-top:5px; }}
  .di {{ display:flex; align-items:center; gap:3px; }}
  .cb {{ display:inline-block; width:8px; height:8px; border:1px solid #B4BAC8; border-radius:2px; }}
  .dl {{ font-family:'Space Mono', monospace; font-size:7.5px; color:#8A91A0; }}
  .empty {{ height:30px; text-align:center; color:#C2C8D4; font-size:13px; padding-top:4px; }}
  .foot {{ margin-top:14px; font-family:'Space Mono', monospace; font-size:9.5px; color:#A3A9B8; }}
</style></head>
<body>
<div class="page">
  <header class="hero">
    <div>
      <div class="kicker">study-superpowers · study pet</div>
      <h1>Sprint Flow</h1>
      <p class="sub">One week = one sprint = one full iteration · each task sits in its stage · Launch is a stage only when a week ships</p>
    </div>
    <div class="brand">
      {PIX}
      <div><div class="brand-name">Study Pet</div><div class="brand-sub">desktop companion</div></div>
    </div>
  </header>
  <div class="note">
    <div class="legend">{legend_html}</div>
    <div class="hint">A dash (—) means the sprint has no work of that kind — normal, not a gap</div>
  </div>
  <section class="rows">{''.join(rows)}</section>
  <div class="foot">PAGE 2 OF THE ROADMAP DESIGN · one iteration per sprint · 14 weeks · 29 Dec 2026 → 5 Apr 2027</div>
</div>
</body></html>
"""

out = r"C:\Users\AHMAD ADAM HAKIMI\AppData\Local\hermes\cache\scratch\study-pet-sprintflow.html"
open(out, "w", encoding="utf-8").write(HTML)
print("wrote", out, len(HTML), "bytes")
