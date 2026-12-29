# Generate the Task Guide mockup HTML (page 3 of the roadmap design) for task 1.1
import html, sys
sys.path.insert(0, r"C:\Users\AHMAD ADAM HAKIMI\AppData\Local\hermes\cache\scratch")
from guides import GUIDES

T = {"id": "1.1", "sprint": 1, "phase": "Plan",
     "text": "Spike UI stack A (PySide6): transparent window, sprite, bubble + 4 buttons"}
SPRINT = {"id": 1, "dates": "29 Dec 2026 – 4 Jan 2027",
          "goal": "Pick the pet's UI stack with evidence.",
          "done": "Chosen stack's spike opens on the desktop: transparent, always-on-top, buttons clickable; decision written"}
DOD = ["notes", "decision"]
PHASE_COLOR = {"Plan": "#4F46E5", "Design": "#0891B2", "Develop": "#16A34A",
               "Test": "#D97706", "Review": "#7C3AED", "Launch": "#DC2626"}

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

def inline_code(s):
    # escape, then turn `code` into <code>code</code>
    e = html.escape(s)
    out, parts = [], e.split("`")
    for i, part in enumerate(parts):
        if i % 2 == 1:
            out.append(f'<code>{part}</code>')
        else:
            out.append(part)
    return "".join(out)

g = GUIDES[T["id"]]
steps = g["steps"]
step_html = []
for i, raw in enumerate(steps):
    st = {"t": raw} if isinstance(raw, str) else raw
    on = (i == 0)  # show one ticked step in the mock
    step_html.append(f'''
      <li class="step{' on' if on else ''}">
        <span class="sb"><span class="cb">{'&#10003;' if on else ''}</span></span>
        <span class="num">{i + 1}.</span>
        <div class="sbody"><div class="stx">{inline_code(st['t'])}</div>{f'<div class="cmd">{html.escape(st["cmd"])}</div>' if st.get('cmd') else ''}</div>
      </li>''')

dod_html = "".join(f'<span class="dodchip">{d}</span>' for d in DOD)
col = PHASE_COLOR[T["phase"]]

HTML = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Study Pet — Task Guide</title>
<style>
  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; padding: 0; background: #F7F5F1; overflow-x: hidden; }}
  body {{ font-family: Inter, sans-serif; color: #1F2430; -webkit-font-smoothing: antialiased; }}
  .page {{ width: 100%; padding: 30px 40px 26px; }}
  .hero {{ display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 12px; }}
  .kicker {{ font-family: 'Space Mono', monospace; font-size: 11px; font-weight: 700; letter-spacing: 2.4px; color: #8A91A0; text-transform: uppercase; margin-bottom: 6px; }}
  h1 {{ font-size: 44px; font-weight: 800; letter-spacing: -1.2px; line-height: 1.05; margin: 0 0 8px; color: #1B1F2A; }}
  .sub {{ font-size: 14px; color: #6A7286; margin: 0; line-height: 1.5; }}
  .brand {{ display: flex; align-items: center; gap: 12px; padding-top: 4px; }}
  .brand-name {{ font-size: 15px; font-weight: 700; }}
  .brand-sub {{ font-size: 11px; color: #8A91A0; margin-top: 2px; }}
  /* detail card */
  #view-task {{ display: flex; justify-content: center; margin-top: 16px; }}
  .detail {{ width: 860px; background: #FFFFFF; border: 1px solid #E6E1D8; border-radius: 18px; padding: 22px 26px 22px; }}
  .dtop {{ display: flex; align-items: center; gap: 12px; margin-bottom: 14px; }}
  .ghost {{ border: 1px solid #DCD6CB; background: #FFFFFF; border-radius: 999px; font-size: 11px; font-weight: 600; color: #6A7286; padding: 6px 11px; }}
  .crumb {{ font-family: 'Space Mono', monospace; font-size: 10.5px; color: #8A91A0; letter-spacing: 0.6px; text-transform: uppercase; }}
  .st {{ border: 0; border-radius: 999px; font-family: 'Space Mono', monospace; font-size: 8px; font-weight: 700; letter-spacing: 0.5px; padding: 3px 7px; margin-left: auto; }}
  .st-todo {{ background: #EEF0F4; color: #6A7286; }}
  .dkicker {{ font-family: 'Space Mono', monospace; font-size: 10.5px; font-weight: 700; letter-spacing: 1.4px; color: #A3A9B8; margin-bottom: 4px; }}
  .dtitle {{ font-size: 24px; font-weight: 800; line-height: 1.22; letter-spacing: -0.4px; margin: 0 0 8px; color: #1B1F2A; }}
  .dgoal {{ font-size: 13px; color: #6A7286; line-height: 1.45; margin-bottom: 14px; }}
  .dgoal b {{ color: #3A4152; font-weight: 700; }}
  .dwhat {{ font-size: 13.5px; line-height: 1.5; color: #2C3242; background: #F8F6F1; border: 1px solid #EDE8DF; border-radius: 10px; padding: 10px 12px; margin-bottom: 16px; }}
  .dsec {{ font-family: 'Space Mono', monospace; font-size: 10px; font-weight: 700; letter-spacing: 1.6px; color: #A3A9B8; margin: 0 0 6px; }}
  .steps {{ list-style: none; margin: 0 0 16px; padding: 0; }}
  .step {{ display: flex; gap: 10px; align-items: flex-start; border-bottom: 1px solid #F0ECE4; padding: 9px 0; }}
  .step:last-child {{ border-bottom: 0; }}
  .sb {{ flex: none; margin-top: 1px; }}
  .cb {{ width: 9px; height: 9px; border: 1px solid #B4BAC8; border-radius: 2px; display: inline-flex; align-items: center; justify-content: center; font-size: 7px; line-height: 1; color: #FFFFFF; background: transparent; }}
  .step.on .cb {{ background: #16A34A; border-color: #16A34A; }}
  .num {{ font-family: 'Space Mono', monospace; font-size: 11px; font-weight: 700; color: #4F46E5; width: 20px; text-align: right; flex: none; padding-top: 1px; }}
  .sbody {{ flex: 1; min-width: 0; }}
  .stx {{ font-size: 13px; line-height: 1.5; color: #2C3242; }}
  .step.on .stx {{ color: #9AA1B1; text-decoration: line-through; }}
  .stx code, .dwhat code {{ font-family: 'Space Mono', monospace; font-size: 11.5px; background: #F1EFEA; border-radius: 4px; padding: 1px 4px; color: #3A2E6E; }}
  .callout {{ background: #FEF9E7; border: 1px solid #F2D183; border-radius: 10px; padding: 10px 12px; font-size: 12.5px; line-height: 1.45; color: #6B4A0B; margin-bottom: 12px; }}
  .callout b {{ font-weight: 700; }}
  .dodline {{ display: flex; gap: 6px; align-items: center; flex-wrap: wrap; margin-bottom: 4px; }}
  .dodlbl {{ font-family: 'Space Mono', monospace; font-size: 9.5px; font-weight: 700; letter-spacing: 1px; color: #A3A9B8; margin-right: 2px; }}
  .dodchip {{ font-family: 'Space Mono', monospace; font-size: 9px; color: #6A7286; background: #F1EFEA; border-radius: 999px; padding: 3px 8px; }}
  .foot {{ margin-top: 14px; text-align: center; font-family: 'Space Mono', monospace; font-size: 9.5px; color: #A3A9B8; }}
</style></head>
<body>
<div class="page">
  <header class="hero">
    <div>
      <div class="kicker">study-superpowers · study pet</div>
      <h1>Task Guide</h1>
      <p class="sub">Click any task in the tracker to open its step-by-step guide · example shown: task 1.1 · Sprint 1</p>
    </div>
    <div class="brand">
      {PIX}
      <div><div class="brand-name">Study Pet</div><div class="brand-sub">desktop companion</div></div>
    </div>
  </header>
  <div id="view-task">
    <div class="detail">
      <div class="dtop">
        <span class="ghost">&#8592; Back to Board</span>
        <span class="crumb">S1 · 29 Dec 2026 – 4 Jan 2027</span>
        <span class="st st-todo">TO DO</span>
      </div>
      <div class="dkicker">TASK 1.1 · PLAN</div>
      <h2 class="dtitle">{html.escape(T['text'])}</h2>
      <div class="dgoal"><b>Sprint goal</b> — {html.escape(SPRINT['goal'])}</div>
      <div class="dwhat">{inline_code(g['what'])}</div>
      <div class="dsec">STEP BY STEP</div>
      <ol class="steps">{''.join(step_html)}</ol>
      <div class="callout"><b>Done when</b> · {html.escape(SPRINT['done'])}</div>
      <div class="dodline"><span class="dodlbl">DoD</span>{dod_html}</div>
    </div>
  </div>
  <div class="foot">PAGE 3 OF THE ROADMAP DESIGN · task guide page (opened by clicking a task card)</div>
</div>
</body></html>
"""

out = r"C:\Users\AHMAD ADAM HAKIMI\AppData\Local\hermes\cache\scratch\study-pet-taskguide.html"
open(out, "w", encoding="utf-8").write(HTML)
print("wrote", out, len(HTML), "bytes")
