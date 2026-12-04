# Portable GitHub Copilot Research Team

A reusable six-role agent team for long-running engineering and research work
with GitHub Copilot CLI across **Linux, macOS, and Windows**. The repository
contains synchronized agent definitions, shared instructions, governance
constitutions, skills, hooks, and their Python validation scripts. It does not
contain project implementation code, project memory, credentials, or Copilot
session data.

## Team Roles & Pinned Models

| Role | Profile | Pinned Model (`--model`) | Effort | Context |
| :--- | :--- | :--- | :---: | :---: |
| **A0 — Research Lead** | `a0-lead` | `gemini-4-carbon` | `high` | `long_context` (1M) |
| **A1 — Research Scientist** | `a1-theory` | `gemini-4-neon` | `high` | `long_context` (1M) |
| **A2 — Engineer** | `a2-implementation` | `gemini-4-hydrogen` | `high` | default |
| **A3 — Experimenter** | `a3-experiment` | `gemini-4-hydrogen` | `medium` | default |
| **A4 — Independent Critic** | `a4-reviewer` | `gpt-6.2-astra` | `high` | default |
| **A5 — Research Secretary** | `a5-knowledge` | `gemini-4-hydrogen` | `medium` | default |

All agent profiles enforce `model-policy: required`, and `.github/copilot/settings.json`
pins both the outer A0 lead session (`gemini-4-carbon`, `high`, `long_context`)
and every specialist subagent (`a1-theory`..`a5-knowledge`).

## Authoritative Governance

All work is governed strictly by three contracts under `contracts/`:

1. `contracts/ORGANIZATIONAL_CONSTITUTION.md` — team roles, selective delegation,
   decision authority, 6-step bounded work cycle, reporting, and stop conditions.
2. `contracts/ENGINEERING_PRINCIPLES.md` — first-principles simplicity, model
   ownership of intelligence, information/capability before constraints,
   evidence before design, scientific evaluation, and generality.
3. `contracts/AGENT_REPORT.md` — structured reporting contract for A1–A5.

## Quick Start (Windows PowerShell & Linux/macOS)

Clone both this control-plane repository and your target implementation
repository (for example `JoyTwin`) side by side:

```powershell
git clone git@github.com:wyaaaattwho/copilot-research-team-config.git
git clone git@github.com:wyaaaattwho/JoyTwin.git
cd copilot-research-team-config
```

Initialize local untracked `config/projects.json` and `docs/` memory files:

```powershell
New-Item -ItemType Directory -Force config, docs | Out-Null
Set-Content config/projects.json '{"active_project":"joytwin","projects":[{"id":"joytwin","name":"JoyTwin","path":"../JoyTwin","role":"active-implementation"}]}'
```

*(Create minimal `docs/PROJECT_STATE.md`, `docs/HANDOFF.md`, `docs/DECISION_LOG.md`,
`docs/EXPERIMENT_LOG.md`, `docs/THEORY_NOTES.md`, and `docs/FAILURE_LOG.md`, then
verify with `python scripts/research_memory/validate.py`.)*

Start A0 and grant access to the target project directory:

```powershell
# Windows PowerShell
copilot --model gemini-4-carbon --effort high --agent a0-lead --add-dir ../JoyTwin
```

```bash
# Linux / macOS
copilot --model gemini-4-carbon --effort high --agent a0-lead --add-dir /absolute/path/to/JoyTwin
```

## Repository Layout

```text
.github/
├── agents/                       # Six profiles: a0-lead .. a5-knowledge
├── copilot/settings.json         # Pinned outer & subagent models/efforts/context
├── hooks/research-safety.json    # Cross-platform PreToolUse guard
├── prompts/start-research-cycle.prompt.md
├── skills/
│   ├── experiment-record/SKILL.md
│   ├── knowledge-capture/SKILL.md
│   └── research-cycle/SKILL.md
└── copilot-instructions.md
contracts/
├── AGENT_REPORT.md
├── ENGINEERING_PRINCIPLES.md
└── ORGANIZATIONAL_CONSTITUTION.md
scripts/research_memory/
├── __init__.py
├── guard_tool.py
└── validate.py
```
