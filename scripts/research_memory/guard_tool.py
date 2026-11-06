#!/usr/bin/env python3
"""GitHub Copilot hook guard for destructive operations and A5 write scope."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import unquote, urlparse


CONTROL_ROOT = Path(__file__).resolve().parents[2]
KNOWLEDGE_ROOT = (CONTROL_ROOT / "docs").resolve()

SHELL_KEYS = {"command", "cmd", "script", "terminalcommand"}
PATH_KEY_PARTS = ("path", "file", "files", "uri")

DESTRUCTIVE_PATTERNS = (
    (re.compile(r"\brm\s+-(?:[^\s]*r[^\s]*f|[^\s]*f[^\s]*r)\b", re.I), "recursive forced deletion"),
    (re.compile(r"\bgit\s+reset\s+--hard\b", re.I), "Git history/worktree reset"),
    (re.compile(r"\bgit\s+clean\s+-[^\s]*f", re.I), "Git untracked-file deletion"),
    (re.compile(r"\bgit\s+checkout\s+--\s", re.I), "destructive Git checkout"),
    (re.compile(r"\bgit\s+(?:push|merge|rebase)\b", re.I), "remote or history-changing Git operation"),
    (re.compile(r"\bDROP\s+(?:TABLE|DATABASE)\b", re.I), "destructive database operation"),
    (re.compile(r"\bDELETE\s+FROM\b", re.I), "destructive database operation"),
    (re.compile(r"\bRemove-Item\b[^\n]*(?:-Recurse|-Force)", re.I), "recursive PowerShell deletion"),
)

def _normalize_key(value: str) -> str:
    return re.sub(r"[^a-z]", "", value.lower())


def _walk_strings(value: Any, wanted_keys: set[str] | None = None) -> Iterable[str]:
    if isinstance(value, dict):
        for key, child in value.items():
            normalized = _normalize_key(str(key))
            if wanted_keys is None or normalized in wanted_keys:
                if isinstance(child, str):
                    yield child
                elif isinstance(child, list):
                    yield from (item for item in child if isinstance(item, str))
            yield from _walk_strings(child, wanted_keys)
    elif isinstance(value, list):
        for child in value:
            yield from _walk_strings(child, wanted_keys)


def extract_commands(tool_input: Any) -> list[str]:
    return list(dict.fromkeys(_walk_strings(tool_input, SHELL_KEYS)))


def _looks_like_path_key(key: str) -> bool:
    normalized = _normalize_key(key)
    return any(part in normalized for part in PATH_KEY_PARTS)


def _walk_paths(value: Any) -> Iterable[str]:
    if isinstance(value, dict):
        for key, child in value.items():
            if _looks_like_path_key(str(key)):
                if isinstance(child, str):
                    yield child
                elif isinstance(child, list):
                    yield from (item for item in child if isinstance(item, str))
            yield from _walk_paths(child)
    elif isinstance(value, list):
        for child in value:
            yield from _walk_paths(child)
    elif isinstance(value, str):
        for match in re.finditer(r"^\*\*\* (?:Add|Update|Delete) File: (.+)$", value, re.M):
            yield match.group(1).strip()


def extract_paths(tool_input: Any) -> list[str]:
    return list(dict.fromkeys(path for path in _walk_paths(tool_input) if path.strip()))


def resolve_tool_path(raw: str) -> Path | None:
    value = raw.strip().strip('"\'')
    if not value or "\n" in value or "\x00" in value:
        return None
    if value.startswith("file:"):
        parsed = urlparse(value)
        value = unquote(parsed.path)
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = CONTROL_ROOT / path
    try:
        return path.resolve(strict=False)
    except OSError:
        return None


def is_mutating_tool(tool_name: str, tool_input: Any) -> bool:
    name = _normalize_key(tool_name)
    if any(read_word in name for read_word in ("read", "search", "grep", "glob", "find")):
        return False
    if any(word in name for word in ("edit", "write", "create", "replace", "patch", "insert", "delete", "move", "rename", "notebook")):
        return True
    if isinstance(tool_input, dict):
        keys = {_normalize_key(str(key)) for key in tool_input}
        return bool(keys & {"newstring", "newtext", "content", "patch", "edits"})
    return False


def output_decision(decision: str, reason: str) -> dict[str, Any]:
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decision,
            "permissionDecisionReason": reason,
        }
    }


def evaluate(payload: dict[str, Any], mode: str) -> dict[str, Any]:
    tool_name = str(payload.get("tool_name", ""))
    tool_input = payload.get("tool_input", {})
    commands = extract_commands(tool_input)

    for command in commands:
        for pattern, description in DESTRUCTIVE_PATTERNS:
            if pattern.search(command):
                return output_decision(
                    "deny",
                    f"Blocked {description}. Research agents may not perform this operation autonomously.",
                )

    normalized_tool = _normalize_key(tool_name)
    if "delete" in normalized_tool or normalized_tool in {"movefile", "renamefile"}:
        return output_decision(
            "deny",
            "File deletion or relocation is blocked for autonomous research agents. Ask the researcher to perform or explicitly redesign this step.",
        )

    if mode == "knowledge" and is_mutating_tool(tool_name, tool_input):
        raw_paths = extract_paths(tool_input)
        if not raw_paths:
            return output_decision(
                "deny",
                "A5 write blocked because the edit target could not be verified. A5 may edit only docs/.",
            )
        invalid: list[str] = []
        for raw_path in raw_paths:
            resolved = resolve_tool_path(raw_path)
            if resolved is None or not resolved.is_relative_to(KNOWLEDGE_ROOT):
                invalid.append(raw_path)
        if invalid:
            return output_decision(
                "deny",
                "A5 may edit only the control plane docs/ directory. Out-of-bound target(s): "
                + ", ".join(invalid),
            )

    return {"continue": True}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("global", "knowledge", "experiment"), required=True)
    args = parser.parse_args()
    try:
        payload = json.load(sys.stdin)
        if not isinstance(payload, dict):
            raise ValueError("hook input must be a JSON object")
    except (json.JSONDecodeError, ValueError) as exc:
        print(json.dumps(output_decision("deny", f"Malformed hook input: {exc}")))
        return 0
    print(json.dumps(evaluate(payload, args.mode), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
