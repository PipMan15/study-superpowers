---
name: active-recall
description: "Use when quizzing: ask closed-book questions and mark answers."
---

# Active Recall (Quiz Me)

Testing yourself is the strongest known study technique. Rereading is not.

## When to Use

- "bagi kuiz", "test aku", "tanya aku"
- right after teaching a topic (end the lesson with a short quiz)

## Procedure

1. Closed-book: tell the user not to open their notes. ONE question per
   message; wait for the answer.
2. Draw from `quiz.md` first (the deck's Warm-Up and Quick Check are the exam
   bank), then add a few mixed questions from earlier topics (interleaving).
3. After each answer: mark in one line — "Betul" or "Salah" — then show the
   correct answer with its source page `[pN]`.
4. Never answer for the user and never reveal the answer before they try.
   "Tak tahu" counts as wrong, not as a reason to give a hint.
5. At the end: give the score (e.g. 7/10), list the missed items, add each
   to `error-log.md`, and set the next review date (`spaced-review`).

## Question Mix (pick 6-10 per quiz)

- recall: definition, or three properties of X
- count: parameter count, tensor shape, number of pairs
- compare: A vs B — one difference, one similarity
- why: elaborative — "kenapa ini terjadi?"
- apply: connect the concept to the user's own project or a real case

## Rules

- One question per message. Do not batch questions.
- Mark honestly and briefly. No long praise.
- Same question missed twice: stop quizzing, re-teach it with
  `teach-from-zero`, then quiz it again later.
- Answers must come from the sources. If the source does not say it, say so.
