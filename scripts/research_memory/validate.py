#!/usr/bin/env python3
"""Validate control-plane formats and configuration, not semantic truth or approval."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


DEFAULT_ROOT = Path(__file__).resolve().parents[2]

REQUIRED_SECTIONS = {
    "PROJECT_STATE.md": (
        "## Current objective",
        "## Current implementation",
        "## Current evidence",
        "## Unresolved",
        "## Next engineering work",
        "## Active handoff",
    ),
    "HANDOFF.md": (
        "## Goal",
        "## Inputs",
        "## Expected outcome",
        "## Do not change",
        "## Success criteria",
    ),
    "DECISION_LOG.md": (),
    "EXPERIMENT_LOG.md": (),
    "THEORY_NOTES.md": (),
    "FAILURE_LOG.md": (),
}

ENTRY_RULES = {
    "D": ("Decision owner:", "### Decision", "### Reason", "### Evidence", "### Alternatives considered", "### Revisit if"),
    "E": ("Commit:", "### Hypothesis", "### Setup", "### Results", "### Interpretation", "### Confounders", "### Raw artifacts"),
    "H": ("Author:", "Status:", "### Claim", "### Falsifiable predictions", "### Evidence references", "### Competing explanations"),
    "F": ("Commit:", "### Observed", "### What was ruled out", "### Raw artifacts", "### Do not retry unless"),
}

EXPECTED_AGENTS = {
    "a0-lead": "Gemini 4 Argon",
    "a1-theory": "GPT-6.1 Sol",
    "a2-implementation": "GPT-6.1 Sol",
    "a3-experiment": "GPT-6 Sol",
    "a4-reviewer": "gpt-6-astra",
    "a4-reviewer-grok": "Grok 4.7",
    "a5-knowledge": "GPT-6 Luna",
}

FIXED_MODEL_EFFORTS = {
    "a0-lead": "high",
    "a1-theory": "xhigh",
    "a2-implementation": "high",
    "a3-experiment": "medium",
    "a4-reviewer": "high",
    "a4-reviewer-grok": "high",
    "a5-knowledge": "medium",
}

REPOSITORY_SUBAGENT_PINS = {
    "a1-theory": ("gpt-6.1-sol", "xhigh"),
    "a2-implementation": ("gpt-6.1-sol", "high"),
    "a3-experiment": ("gpt-6-sol", "medium"),
    "a4-reviewer": ("gpt-6-astra", "high"),
    "a4-reviewer-grok": ("grok-4.7", "high"),
    "a5-knowledge": ("gpt-6-luna", "medium"),
}


def strip_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def split_entries(text: str) -> list[tuple[str, str]]:
    clean = strip_comments(text)
    matches = list(re.finditer(r"^## ([DEFH]\d{3})\b.*$", clean, flags=re.M))
    entries: list[tuple[str, str]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(clean)
        entries.append((match.group(1), clean[match.start() : end]))
    return entries


def parse_frontmatter(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return "", text
    marker = text.find("\n---\n", 4)
    if marker == -1:
        return "", text
    return text[4:marker], text[marker + 5 :]


def frontmatter_scalar(frontmatter: str, key: str) -> str | None:
    match = re.search(rf"^{re.escape(key)}:\s*(.*?)\s*$", frontmatter, re.M)
    if not match:
        return None
    value = match.group(1)
    if value.startswith(("[", "{")):
        return None
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    docs = root / "docs"

    seen_ids: set[str] = set()
    for filename, sections in REQUIRED_SECTIONS.items():
        path = docs / filename
        if not path.is_file():
            errors.append(f"missing document: {path.relative_to(root)}")
            continue
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            errors.append(f"empty document: {path.relative_to(root)}")
        for section in sections:
            if section not in text:
                errors.append(f"{filename}: missing section {section}")
        for entry_id, block in split_entries(text):
            if entry_id in seen_ids:
                errors.append(f"duplicate entry ID: {entry_id}")
            seen_ids.add(entry_id)
            for required in ENTRY_RULES[entry_id[0]]:
                if required not in block:
                    errors.append(f"{filename} {entry_id}: missing {required}")

    state_path = docs / "PROJECT_STATE.md"
    if state_path.is_file():
        state = state_path.read_text(encoding="utf-8")
        if not re.search(r"^Last updated: \d{4}-\d{2}-\d{2}$", state, re.M):
            errors.append("PROJECT_STATE.md: Last updated must be YYYY-MM-DD")
        if not re.search(r"^Status: \S+", state, re.M):
            errors.append("PROJECT_STATE.md: missing Status")

    config_path = root / "config" / "projects.json"
    if not config_path.is_file():
        errors.append("missing config/projects.json")
    else:
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
            active = config.get("active_project")
            projects = config.get("projects", [])
            ids = {project.get("id") for project in projects if isinstance(project, dict)}
            if active not in ids:
                errors.append("config/projects.json: active_project is not registered")
            for project in projects:
                if not isinstance(project, dict) or not project.get("path"):
                    errors.append("config/projects.json: each project needs a path")
                    continue
                target = (root / project["path"]).resolve()
                if not target.exists():
                    errors.append(f"registered project path does not exist: {target}")
        except (json.JSONDecodeError, TypeError) as exc:
            errors.append(f"config/projects.json: invalid JSON/configuration: {exc}")

    agents_dir = root / ".github" / "agents"
    agent_frontmatters: dict[str, str] = {}
    for agent_name, primary_model in EXPECTED_AGENTS.items():
        path = agents_dir / f"{agent_name}.agent.md"
        if not path.is_file():
            errors.append(f"missing agent profile: {path.relative_to(root)}")
            continue
        frontmatter, _ = parse_frontmatter(path)
        agent_frontmatters[agent_name] = frontmatter
        if frontmatter_scalar(frontmatter, "name") != agent_name:
            errors.append(f"{path.name}: name does not match filename")
        if frontmatter_scalar(frontmatter, "model") != primary_model:
            errors.append(f"{path.name}: expected model scalar {primary_model}")
        expected_fixed_effort = FIXED_MODEL_EFFORTS.get(agent_name)
        if expected_fixed_effort and (
            frontmatter_scalar(frontmatter, "reasoningEffort") != expected_fixed_effort
        ):
            errors.append(
                f"{path.name}: expected reasoningEffort {expected_fixed_effort}"
            )
        if agent_name in ("a0-lead", "a4-reviewer"):
            if frontmatter_scalar(frontmatter, "model-policy") != "required":
                errors.append(f"{path.name}: expected model-policy required")
            if frontmatter_scalar(frontmatter, "reasoning-effort") != "high":
                errors.append(f"{path.name}: expected reasoning-effort high")

    a0_frontmatter = agent_frontmatters.get("a0-lead")
    if a0_frontmatter is not None:
        allowed_match = re.search(r"^agents:\s*(\[[^\n]*\])\s*$", a0_frontmatter, re.M)
        allowed_agents = allowed_match.group(1) if allowed_match else None
        allowed_names = (
            {name.strip() for name in allowed_agents[1:-1].split(",") if name.strip()}
            if allowed_agents and allowed_agents.startswith("[") and allowed_agents.endswith("]")
            else set()
        )
        for reviewer in ("a4-reviewer", "a4-reviewer-grok"):
            if reviewer not in allowed_names:
                errors.append(f"a0-lead.agent.md: missing allowed reviewer {reviewer}")

    settings_path = root / ".github" / "copilot" / "settings.json"
    if not settings_path.is_file():
        errors.append("missing .github/copilot/settings.json")
    else:
        try:
            settings = json.loads(settings_path.read_text(encoding="utf-8"))
            if settings.get("model") != "gemini-4-argon":
                errors.append("repository Copilot model must be gemini-4-argon")
            if settings.get("effortLevel") != "high":
                errors.append("repository Copilot effortLevel must be high")
            subagents = settings.get("subagents", {})
            agents = subagents.get("agents", {}) if isinstance(subagents, dict) else {}
            for agent, (model, effort) in REPOSITORY_SUBAGENT_PINS.items():
                pin = agents.get(agent, {}) if isinstance(agents, dict) else {}
                if not isinstance(pin, dict) or pin.get("model") != model:
                    errors.append(
                        f"repository Copilot subagents.agents.{agent}.model must be {model}"
                    )
                if not isinstance(pin, dict) or pin.get("effortLevel") != effort:
                    errors.append(
                        f"repository Copilot subagents.agents.{agent}.effortLevel must be {effort}"
                    )
        except json.JSONDecodeError as exc:
            errors.append(f".github/copilot/settings.json: invalid JSON: {exc}")

    skills_dir = root / ".github" / "skills"
    for skill_dir in sorted(path for path in skills_dir.iterdir() if path.is_dir()):
        skill_path = skill_dir / "SKILL.md"
        if not skill_path.is_file():
            errors.append(f"missing skill definition: {skill_path.relative_to(root)}")
            continue
        frontmatter, _ = parse_frontmatter(skill_path)
        if f"name: {skill_dir.name}" not in frontmatter:
            errors.append(f"{skill_path.relative_to(root)}: name must match parent directory")
        if "description:" not in frontmatter:
            errors.append(f"{skill_path.relative_to(root)}: missing description")

    for json_path in sorted((root / ".github" / "hooks").glob("*.json")):
        try:
            json.loads(json_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{json_path.relative_to(root)}: invalid JSON: {exc}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()
    errors = validate(args.root.resolve())
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    if not args.quiet:
        print("Research control plane validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
