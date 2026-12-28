# Contributing to Study Superpowers

Thanks for helping. This repo is small: plain-markdown skills plus a tiny
Hermes plugin shim. Everything you need is below.

## Ways to contribute

- New to GitHub? Read [ONBOARDING.md](ONBOARDING.md) first.
- Bug report or idea → open an Issue.
- Fix a skill or add a new one → **fork + Pull Request**. `main` is protected,
  so direct pushes are rejected for collaborators; every change goes through a PR
  with one approving review.

## Repo layout

| Path | What it is |
|---|---|
| `skills/<name>/SKILL.md` | One skill per folder. Folder name = skill name. |
| `skills/using-study-superpowers/SKILL.md` | The workflow/rule skill; its body is also the bootstrap Hermes injects on the first turn. |
| `.hermes-plugin/` | Hermes loader: registers every `skills/*/SKILL.md` and injects the bootstrap. |
| `README.md` | The only other place skills are listed (the "What's inside" table). |

Skills are auto-discovered: a new folder under `skills/` with a `SKILL.md` is
registered by the plugin at load time. Nothing to add to `plugin.yaml`.

## Skill format

```markdown
---
name: my-skill
description: "Use when <trigger>: <what it does>."
---

# My Skill

Body...
```

Rules:

- `name` must equal the folder name.
- `description` is one line, starts with `Use when`, stays short (the existing
  ones are 56–64 characters). Never put the category name in it.
- Write the body as instructions to the agent (imperative): small numbered
  steps, one idea per skill.
- When a skill refers to slides, cite the source page as `[p12]` — skills
  answer from sources, never from memory.
- Keep the "reply in the user's language" rule: the learner mixes Malay and
  English.
- New or renamed skill → update the README "What's inside" table. If it
  changes the study workflow or its order, update
  `skills/using-study-superpowers/SKILL.md` too (that is what the agent sees
  as its bootstrap).
- Do not edit `.hermes-plugin/` unless the loader itself needs new behaviour.

## Test locally before opening a PR

```bash
hermes plugins validate .hermes-plugin     # must end with "Validation passed."
hermes plugins install <your-github-user>/study-superpowers --enable --yes-deps
# then start a new Hermes session; skills load as study-superpowers:<name>
```

Other agents just copy the skills folder, e.g. `cp -r skills/* ~/.claude/skills/`.

## Pull request checklist

- [ ] Only `skills/` and `README.md` touched (unless the PR is a loader change).
- [ ] Frontmatter `name` equals the skill folder name.
- [ ] `description` is one line starting with `Use when ...`.
- [ ] New skill added to the README table.
- [ ] `hermes plugins validate .hermes-plugin` passes.
- [ ] One or two lines say what changed and which study problem it fixes.

Keep PRs small — one skill or one fix per PR — and link the issue if there is
one. Merge is squash; the branch is deleted afterwards.

## License

By contributing you agree your contribution is licensed under MIT — see
[LICENSE](LICENSE).
