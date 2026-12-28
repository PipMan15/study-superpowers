"""Hermes plugin entry point for study-superpowers.

Registers every study skill with Hermes' native skill loader and injects a
short bootstrap on the first turn so the model knows the study workflow
exists. Skills stay namespaced as ``study-superpowers:<name>``.
"""

import os
import re
from pathlib import Path

BOOTSTRAP_MARKER = "study-superpowers bootstrap for hermes"


def _skills_dir() -> str:
    """Locate the skills/ tree for either supported install layout.

    - git-clone install: plugin dir is the repo root, so `.hermes-plugin/`
      and `skills/` are siblings.
    - flattened install: `skills/` sits next to this module.
    """
    here = os.path.dirname(os.path.realpath(__file__))
    candidates = (
        os.path.realpath(os.path.join(here, "..", "skills")),
        os.path.realpath(os.path.join(here, "skills")),
    )
    for cand in candidates:
        if os.path.isfile(os.path.join(cand, "using-study-superpowers", "SKILL.md")):
            return cand
    raise RuntimeError(
        "study-superpowers plugin: cannot find the skills/ tree "
        f"(looked at {candidates})."
    )


def _strip_frontmatter(content: str) -> str:
    match = re.match(r"^---\n[\s\S]*?\n---\n([\s\S]*)$", content)
    return (match.group(1) if match else content).strip()


def _frontmatter_value(content: str, key: str) -> str:
    """Return a flat ``key: value`` scalar from a SKILL.md frontmatter block."""
    match = re.match(r"^---\n([\s\S]*?)\n---\n", content)
    if not match:
        return ""
    for line in match.group(1).splitlines():
        name, sep, value = line.partition(":")
        if sep and name.strip() == key:
            return value.strip().strip("\"'")
    return ""


def _build_bootstrap(skills_dir: str) -> str:
    with open(
        os.path.join(skills_dir, "using-study-superpowers", "SKILL.md"),
        encoding="utf-8",
    ) as f:
        body = _strip_frontmatter(f.read())

    return (
        "<STUDY_SUPERPOWERS>\n"
        f"{BOOTSTRAP_MARKER}\n\n"
        "You have study-superpowers: evidence-based study skills "
        "(active recall, spaced repetition, interleaving, Feynman, error log). "
        "When the user studies, revises, quizzes, plans study or builds notes, "
        "follow this workflow. Load a skill with "
        '`skill_view("study-superpowers:<skill-name>")`.\n\n'
        f"{body}\n\n"
        f"Skills directory: `{skills_dir}`\n"
        "</STUDY_SUPERPOWERS>"
    )


def register(ctx):
    skills_dir = _skills_dir()
    bootstrap = _build_bootstrap(skills_dir)

    # Register every skill with Hermes' native loader (skill_view loads on demand).
    # register_skill needs a pathlib.Path — a str breaks plugin loading.
    for name in sorted(os.listdir(skills_dir)):
        skill_md = os.path.join(skills_dir, name, "SKILL.md")
        if os.path.isfile(skill_md):
            with open(skill_md, encoding="utf-8") as f:
                description = _frontmatter_value(f.read(), "description")
            ctx.register_skill(name, Path(skill_md), description=description)

    def pre_llm_call(
        session_id=None,
        user_message=None,
        conversation_history=None,
        is_first_turn=None,
        model=None,
        platform=None,
        **kwargs,
    ):
        if os.environ.get("STUDY_SUPERPOWERS_DISABLE"):
            return None
        if is_first_turn and platform != "subagent":
            return {"context": bootstrap}
        return None

    ctx.register_hook("pre_llm_call", pre_llm_call)
