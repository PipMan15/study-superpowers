# Onboarding: your first contribution to Study Superpowers

This guide is for you if you have never used GitHub. It takes about 2 hours
in total, split into four short sessions. Do them in order. After Phase 1 you
already have a merged contribution.

## What you are working on

Study Superpowers is a plugin for **Hermes Agent** (an AI agent). It adds study
skills: active recall quizzes, spaced review, Feynman, error logs, and so on.

Three things matter:

| Part | What it is | Do you touch it? |
|---|---|---|
| `skills/<name>/SKILL.md` | A skill: plain Markdown instructions for the AI, with YAML frontmatter (`name`, `description`) | Yes — this is where you write |
| `.hermes-plugin/` | The loader that registers every skill with Hermes | Rarely, ask first |
| `README.md` | The list of skills (table "What's inside") | Yes, when you add a skill |

A new skill needs **no registration**: a new folder under `skills/` with a
`SKILL.md` is discovered automatically. Open `skills/study-plan/SKILL.md` to
see what one looks like.

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the exact format rules and the PR
checklist.

## How changes travel

You never change the real repo directly. The flow is:

1. You **fork** the repo — your own copy on GitHub.
2. You edit a file in your copy, on a **branch** (a named line of work).
3. You open a **Pull Request (PR)** — "please take these changes".
4. Adam reviews it, asks for fixes or approves it.
5. It is **merged** into `main` — done.

`main` is protected: direct pushes are rejected for collaborators and the PR
needs one approving review. That is a safety net, not a fence.

---

## Phase 0 — Understand the pieces (15 min, no tools)

- Open `skills/study-plan/SKILL.md` and read it top to bottom.
- Open `README.md`, find that skill in the "What's inside" table.
- Open `.hermes-plugin/plugin.yaml` and `skills/using-study-superpowers/SKILL.md`.

Checkpoint: you can explain back what a *skill* is vs what the *plugin* is.

## Phase 1 — First PR using only the website (30 min, no installs)

On github.com, signed in as yourself:

1. Go to `https://github.com/adamnaemman/study-superpowers` and click **Fork**
   (top right). You now own `https://github.com/<you>/study-superpowers`.
2. In **your fork**, go to `skills/study-plan/SKILL.md` → pencil icon (**Edit**).
3. Make a tiny change (fix a typo, tighten a sentence). Keep the frontmatter
   and the format intact.
4. At the bottom: write a short commit message ("Fix typo in study-plan"),
   choose **"Create a new branch"**, click **Commit changes**.
5. Click **Contribute** → **Open pull request** → write one line on what you
   changed → **Create pull request**.
6. Watch the PR page: Adam will comment or approve. If he asks for a change,
   just edit the file again on the same branch.

Checkpoint: a merged PR in the repo by you.

## Phase 2 — Local tooling (1 hour, once)

Install once:

1. [Git for Windows](https://git-scm.com/download/win) — accept the defaults.
2. [GitHub CLI](https://cli.github.com/) — then in a terminal run `gh auth login`,
   choose GitHub.com → HTTPS → login with a browser.
3. Make sure the repo has your fork from Phase 1 (Fork button on the repo page).

Then the working loop you will repeat forever:

```bash
git clone https://github.com/<you>/study-superpowers.git
cd study-superpowers
git switch -c add-mock-exam-skill        # a new name for each piece of work

# edit a skill, e.g. create skills/mock-exam/SKILL.md and add it to README.md

hermes plugins validate .hermes-plugin   # must say "Validation passed."
git add . && git commit -m "Add mock-exam skill"
git push -u origin add-mock-exam-skill
gh pr create --fill
gh pr view --web
```

After a PR is merged, sync before starting the next piece (the `remote add`
is once only):

```bash
git remote add upstream https://github.com/adamnaemman/study-superpowers.git
git fetch upstream && git switch main && git merge upstream/main
```

Checkpoint: you opened a PR from the terminal, not the website.

## Phase 3 — Run the plugin for real (1 hour)

To see a skill actually drive the AI you need Hermes Agent installed:
see https://hermes-agent.nousresearch.com/docs

Install your fork as a plugin, then open a new Hermes session:

```bash
hermes plugins install <you>/study-superpowers --enable --yes-deps
```

Try a skill: type "quiz me" or "study plan, exam in 5 days". Skills load as
`study-superpowers:<name>`, and on the first turn the agent gets the
bootstrap from `skills/using-study-superpowers/SKILL.md`.

Checkpoint: you changed a skill, reinstalled your fork, and saw the changed
behaviour in a session.

## Rules that keep the repo healthy

- One PR = one skill or one fix. Small PRs get merged fast.
- Never edit `skills/using-study-superpowers/SKILL.md` or `.hermes-plugin/`
  without asking first — they are the bootstrap and loader everything depends on.
- Description in frontmatter: one line, starts with `Use when ...`, ~65 chars max.
- Skills answer from sources, citing pages like `[p12]` — never from memory.
- Reply in the learner's language (Malay + English terms is normal here).

## Starter task

Add one new skill end-to-end: `skills/mock-exam/SKILL.md` — run an
exam-style practice test for a topic (closed book, one question at a time,
mark at the end, log mistakes in the error log). Use the existing
`active-recall` and `error-log` skills as models, add the row to the README
table, and open a PR titled "Add mock-exam skill".
