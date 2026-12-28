---
name: study-notebook
description: "Use when studying a week: build the week's study notebook."
---

# Study Notebook

Every week (or topic) being studied gets its own notebook INSIDE that week's
folder. Never one global folder at the course root.

## Layout

```
<course>/<NN_Week-NN...>/
  Study-Notebook/
    sources/         extracted source text, one .md per deck, pages as ## [pN]
    guide.md         summary of the topic, cites [pN]
    quiz.md          questions first, answer key at the bottom
    flashcards.md    | Question | Answer | table
    progress.md      what is done + review dates + status per topic
    plan.md          optional, from study-plan
    error-log.md     from error-log
```

## Procedure

1. Find the week folder: the folder named after that week (e.g. `10_Week-10`).
2. If slides come as a zip in that folder:
   `unzip -o -q "<zip>" -d "<week folder>"` and keep the zip.
3. Extract every deck's text into `Study-Notebook/sources/<slug>.md`:
   PDF with pymupdf (not `fitz`), PPTX with python-pptx, page marker
   `## [pN]` before each page. Never edit or delete sources.
4. Read the whole deck, then write from the deck's own numbers and shapes:
   - `guide.md` — sections in the deck's own structure, each with `[pN]`
   - `quiz.md` — 15-30 questions; answer key at the bottom with `[pN]`;
     include the deck's Warm-Up and Quick Check questions (they are the
     exam bank)
   - `flashcards.md` — one row per fact: question, answer `[pN]`
   - `progress.md` — review table `topic | learned | R+1 | R+3 | R+7 | R+14 | R+30`
5. Check the files exist and are not empty, then tell the user the path.

## Rules

- Every claim cites its page `[pN]`; answers come from sources only.
- If something is not in the sources, say so instead of inventing it.
- No extraction `.txt` files left lying around outside the notebook.
- In later sessions read `Study-Notebook/` first; re-extract only if missing.
- A deck that prints answers beside the questions is fine: cover the answer
  when quizzing, reveal after the user answers.

## Example source header

```
---
source: 10_Week-10/Week10_Day1_Hybrid Model Design.pdf
pages: 37
extracted: 2026-12-28
---

# Week 10 Day 1 - Hybrid Model Design

## [p1]
...
```
