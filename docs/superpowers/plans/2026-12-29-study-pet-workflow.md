# Study Pet — Team Workflow (2 people, Scrum-lite + kanban)

Team: Adam + 1 collaborator. Sprint = 1 week (the 14 sprints in
`2026-12-29-study-pet-plan.md`). Board: `docs/superpowers/design/study-pet-roadmap.html`
(status chips + DoD). Task steps: click a task in the tracker.

## Per-task superpowers loop (every task — design, plan, verify, report)

Every task runs through superpowers and leaves a written report the partner can
review in detail:

1. **Design** — `superpowers:brainstorming`: what/why, the approach, the
   alternatives → section 1 of the report.
2. **Plan** — `superpowers:writing-plans`: checkbox steps (start from the task
   guide, adjust to the real build) → section 2 of the report.
3. **Execute** — do the steps; TDD where there is logic to test.
4. **Verify** — `superpowers:verification-before-completion`: paste the evidence
   (commands, outputs, screenshots, measurements) → section 3 of the report.
5. **Report + PR** — write
   `docs/superpowers/reports/sprint-<NN>/<task-id>-<slug>.md` from
   `docs/superpowers/reports/TEMPLATE.md`, push the branch, open the PR →
   partner reviews report + code.

The report is what the reviewer reads first: Design → Plan → What happened
(evidence) → Verdict → Files changed.

## The fixed loop, every sprint

**1. Sprint planning — first day of the sprint, 30 min**
- Open the sprint card: read its **GOAL** and **Done when** (acceptance).
- Look at the sprint's tasks; click each one and read the step-by-step guide.
  Anything unclear → question to the partner, not a guess.
- Split the tasks: **one owner each** (Adam / collaborator), write it down.
- Every task starts at status **TO DO**.

**2. Daily standup — every day, 5–10 min, by text is fine**
- What I finished yesterday.
- What I take today (move it **TO DO → DOING**).
- Any blocker (told the same day, not at review).

**3. Task flow (kanban, per task)**
`TO DO` → `DOING` → `REVIEW` → `DONE`
- Start the task → DOING.
- Work done (DoD boxes ticked for its stage) → REVIEW.
- The **other person** checks it (~10 min, acceptance + DoD) → DONE, or back
  to DOING with a note.
- WIP rule: **max 1 task in DOING per person.** Nothing new starts before the
  current one is in REVIEW/DONE.

**4. Sprint review — last day of the sprint, 20 min**
- Demo what runs: go through the sprint's **Done when** line item by item.
- Tick statuses; anything unfinished → carry to next sprint's list with a
  note (never silently drop).
- If a milestone badge (◆) is on the sprint, it is reached only when review
  passes.

**5. Retro — after review, 10 min**
Three questions, honest answers:
- What went well?
- What went badly?
- One change for next sprint (write it down).

**6. Next sprint** → back to 1.

## Rules

- A task is done when its **DoD** boxes are ticked (Plan: notes + decision ·
  Design: spec + ok · Develop: code + test + commit · Test: passes ·
  Review: reviewed · Launch: tag + notes).
- If a task turns out bigger than a day, split it in planning, not mid-week.
- Scope change mid-sprint: only by agreement of both; log it.
- If the stack / design changes what we decided, update the design doc /
  plan **in the same PR**, not later.
- One branch per task or small group (`task/1.1-pyside6-spike`); PR into the
  working branch; the partner does the review.

## Sprint 1 example (what "following the flow" looks like)

| When | What |
|---|---|
| Day 1 (planning) | Read S1 goal; split: Adam 1.1 PySide6 spike + 1.4 bridge probe; Collaborator 1.2 Wails + 1.3 Flutter; 1.5 shared on Friday. All TO DO. |
| Day 2–5 (daily) | Each moves own task TO DO → DOING → REVIEW → DONE (partner checks). Standup text daily. |
| Day 6–7 (review + retro) | Compare spike results → fill the comparison table → decide the stack (task 1.5). Retro. |
| Next day | Sprint 2 planning with the decided stack. |
