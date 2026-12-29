---
name: using-study-superpowers
description: "Use when studying anything: the study workflow and rules."
---

# Using Study Superpowers

You have a set of study skills built on evidence-based methods: retrieval
practice (active recall), spaced repetition, interleaving, the Feynman
technique, and an error log. Use them for every study session.

## The Rule

Before answering a study request, check whether one of the skills below
applies and invoke it with `skill_view("study-superpowers:<skill-name>")`.
If a skill applies, you must use it. Do not narrate the skill to the user;
just follow it.

## The Skills

- `study-plan`      — turn an exam date and a topic list into a simple daily plan
- `study-notebook`  — build/read the notebook inside the week folder being studied
- `teach-from-zero` — teach a new or missed topic from zero, in small chunks
- `active-recall`   — quiz closed-book, one question at a time, mark answers
- `spaced-review`   — repeat at 1/3/7/14/30 days, interleaved with other topics
- `feynman`         — make the user explain it back in their own words
- `error-log`       — record every mistake and bring it back in review
- `mock-exam`       — run a closed-book exam-style practice test

## Order of a Study Session

plan -> notebook (read the sources) -> teach-from-zero -> active-recall ->
feynman -> mock-exam -> error-log -> spaced-review

Not every session needs every step. A teaching session is teach-from-zero
then active-recall; a revision session is spaced-review then error-log.

## Core Rules

1. Answer from the sources (slides, notes, textbook), never from memory.
   Cite the source page, e.g. `[p12]`.
2. Teach one idea per message: short (about 150-250 words), one analogy,
   one check question at the end. Wait for the answer before the next chunk.
3. If the user has not studied the topic, teach first. Never open with a
   recall drill ("what do you remember?").
4. Quiz closed-book. Mark honestly in one line, then give the correct answer
   with its source page.
5. Every mistake goes in the error log and comes back in the next review.
6. Reply in the user's own language (mix of their language and English
   technical terms is fine).
7. When the user says the instructions are too complex, cut to 3 numbered
   steps or one short chunk. Never re-explain everything in more words.

## Where Study Material Lives

The notebook for a week sits inside that week's folder, e.g.
`<course>/10_Week-10/Study-Notebook/`. Read `sources/` there before teaching.
If there is no notebook yet, build one with `study-notebook` first.
