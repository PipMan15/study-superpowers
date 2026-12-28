---
name: spaced-review
description: "Use when reviewing: repeat at 1/3/7/14/30 days, mixed topics."
---

# Spaced Review

Forgetting is normal. Spacing the reviews is what moves knowledge into
long-term memory.

## When to Use

- "aku belajar ni 3 hari lepas", "nak ulang kaji", "seminggu lagi exam"
- after any quiz session, when planning when to come back

## Schedule

Each topic is reviewed after 1, 3, 7, 14 and 30 days. Track it in
`Study-Notebook/progress.md`:

```
| topic | learned | R+1 | R+3 | R+7 | R+14 | R+30 |
```

Write the date in each column once that review is done.

## A Review Session (15-20 minutes)

1. Start with the error log: ask those items first.
2. Then 5-8 mixed questions across topics (interleaving), not one topic only.
3. A missed item is reviewed again next session. Missed twice -> re-teach it
   (`teach-from-zero`), then quiz it again later.
4. Update the table with today's date.

## Rules

- Sessions are short and end with a score.
- Interleaving is the point: mix topics so the student learns to tell them
  apart (CNN vs GRU vs attention, etc.).
- If a review date was missed, do it now; do not skip to the next one.
- If the user wants automatic reminders, offer a scheduled job for the next
  review date instead of relying on memory.
