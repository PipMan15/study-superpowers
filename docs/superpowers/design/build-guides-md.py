"""Generate one Markdown guide per task from docs/superpowers/design/guides.py.

Why: a collaborator's Hermes (weaker model) cannot click the HTML tracker;
one small md file per task is easier to follow than the 24 KB guides.py.

Source of truth: docs/superpowers/design/guides.py (GUIDES) and the TASKS list
in build-roadmap-html.py. Re-run this after editing either.

Usage: python build-guides-md.py <repo-root>
Writes: docs/superpowers/guides/<task-id>.md + README.md index.
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
design = root / "docs" / "superpowers" / "design"
out_dir = root / "docs" / "superpowers" / "guides"
out_dir.mkdir(parents=True, exist_ok=True)

# --- GUIDES dict (pure python literal) ---
ns = {}
exec((design / "guides.py").read_text(encoding="utf-8"), ns)
GUIDES = ns["GUIDES"]

# --- TASKS list from build-roadmap-html.py: [(sprint, id, phase, text), ...] ---
html_py = (design / "build-roadmap-html.py").read_text(encoding="utf-8")
tasks = re.findall(
    r'^\s*\((\d+),\s*"([\d.]+)",\s*"(\w+)",\s*"(.*?)"\),\s*$', html_py, flags=re.M
)
assert len(tasks) == 43, f"expected 43 tasks, got {len(tasks)}"

DOD = {"Plan": "notes, decision", "Design": "spec, ok", "Develop": "code, test, commit",
       "Test": "passes", "Review": "reviewed", "Launch": "tag, notes"}


def slug(text: str) -> str:
    words = re.sub(r"[^a-zA-Z0-9 ]+", " ", text).split()
    return "-".join(w.lower() for w in words[:5]) or "task"


index_rows = []
missing = []
for sprint, tid, phase, text in tasks:
    g = GUIDES.get(tid)
    if not g:
        missing.append(tid)
        continue
    lines = [f"# Task {tid} — {text}", "",
             f"**Sprint {sprint} · Phase: {phase} · DoD: {DOD.get(phase, '')}**", "",
             "## What", "", g.get("what", "").strip(), "", "## Steps", ""]
    for i, st in enumerate(g.get("steps", []), 1):
        if isinstance(st, dict):
            lines.append(f"{i}. {st.get('t', '').strip()}")
            if st.get("cmd"):
                lines += ["", "   ```", "   " + st["cmd"], "   ```", ""]
        else:
            lines.append(f"{i}. {st.strip()}")
    lines += ["", "## Done when", ""]
    for d in DOD.get(phase, "").split(", "):
        if d:
            lines.append(f"- [ ] {d}")
    sn = f"{int(sprint):02d}"
    lines += ["", "## Report", "",
              "Copy `docs/superpowers/reports/TEMPLATE.md` → "
              f"`docs/superpowers/reports/sprint-{sn}/{tid}-<short-name>.md` "
              "(e.g. `1.1-pyside6-spike.md`) and fill it, then open the PR "
              "(see `AGENTS.md` and the workflow doc).", ""]
    (out_dir / f"{tid}.md").write_text("\n".join(lines), encoding="utf-8")
    index_rows.append(f"| {tid} | S{sprint} | {phase} | [{text}]({tid}.md) |")

readme = [
    "# Task guides", "",
    "One file per task — generated from `docs/superpowers/design/guides.py` by "
    "`docs/superpowers/design/build-guides-md.py` (do not edit by hand).", "",
    "| Task | Sprint | Phase | Title |", "|---|---|---|---|",
    *index_rows, "",
    "Workflow: `docs/superpowers/plans/2026-12-29-study-pet-workflow.md` · "
    "rules: `AGENTS.md` (repo root).", "",
]
(out_dir / "README.md").write_text("\n".join(readme), encoding="utf-8")
print(f"wrote {len(index_rows)} task guides + README.md to {out_dir}")
if missing:
    print("no guide for:", ", ".join(missing))
