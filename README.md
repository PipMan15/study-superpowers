# Study Superpowers

Study skills for AI agents — like superpowers, but for learning instead of
coding. Built on evidence-based study methods: **active recall**, **spaced
repetition**, **interleaving**, **Feynman technique**, and an **error log**.

Works natively with **Hermes Agent** (ships its own `.hermes-plugin/`). The
skills are plain `SKILL.md` files, so other agents (Claude Code, Codex,
Cursor, …) can use them by copying `skills/` into their skills folder.

## What's inside

| Skill | What it does |
|---|---|
| `using-study-superpowers` | The workflow and rules (bootstrap) |
| `study-plan` | Exam date + topic list → simple daily plan |
| `study-notebook` | Per-week notebook inside the week folder: `sources/`, `guide.md`, `quiz.md`, `flashcards.md`, `progress.md` |
| `teach-from-zero` | Teach a missed or new topic from scratch in small chunks |
| `active-recall` | Closed-book quiz, one question at a time, marked |
| `spaced-review` | Review at 1 / 3 / 7 / 14 / 30 days, interleaved |
| `feynman` | Student explains it back in their own words |
| `error-log` | Every mistake logged and brought back in review |
| `mock-exam` | Run a closed-book exam-style practice test |

## Study notebook layout

The notebook for a week lives **inside that week's folder**:

```
<course>/10_Week-10/
  Study-Notebook/
    sources/        extracted slide text with [pN] page markers
    guide.md        summary, cites source pages
    quiz.md         questions + answer key
    flashcards.md   question | answer
    progress.md     review dates table
    error-log.md    mistakes
    plan.md         optional
```

## Install (Hermes Agent)

```bash
hermes plugins install adamnaemman/study-superpowers --enable --yes-deps
```

Then start a new session. Skills load namespaced as
`study-superpowers:<skill-name>`; the plugin injects a short bootstrap on
the first turn so the agent knows the workflow exists.

To turn the bootstrap off without removing the plugin, set
`STUDY_SUPERPOWERS_DISABLE=1` in `~/.hermes/.env`.

## Usage

Just talk to the agent:

- "study week 10 — I missed the class" → `study-notebook` + `teach-from-zero`
- "quiz me" → `active-recall`
- "explain it back to you" → `feynman`
- "what should I study today? exam is in 5 days" → `study-plan`
- "review what I learned 3 days ago" → `spaced-review`

## Other agents

The skills are plain markdown with YAML frontmatter:

```bash
cp -r skills/* ~/.claude/skills/      # or your agent's skills folder
```

The Hermes bootstrap/plugin code (`.hermes-plugin/`) is not needed there;
the skills' own descriptions are enough for skills-aware agents to pick them.

## Contributing

Fork, branch, open a Pull Request — see [CONTRIBUTING.md](CONTRIBUTING.md) for
the skill format and the PR checklist. New to GitHub? Start with
[ONBOARDING.md](ONBOARDING.md).

## License

MIT — see [LICENSE](LICENSE).
