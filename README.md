# Portable GitHub Copilot Research Team

A reusable six-role agent team for long-running engineering and research work
with GitHub Copilot CLI. The repository contains synchronized agent definitions,
shared instructions, governance contracts, skills, hooks, and their Python
support scripts. It does not contain project implementation code, project memory,
credentials, or Copilot session data.

The workflow is execution-first: the lead delegates implementation and
experiments, accepts engineering results from real tests and runtime evidence,
and requests adversarial review only when it is useful.

## Team design

| Role | Responsibility | Default model | Effort |
|---|---|---|---|
| A0 Lead | Objectives, prioritization, delegation, integration, and delivery | Gemini 4 Argon | High |
| A1 Theory | Research, mechanisms, competing hypotheses, and difficult diagnosis | GPT-6.1 Sol | XHigh |
| A2 Implementation | Bounded code changes, repairs, and focused tests | GPT-6.1 Sol | High |
| A3 Experiment | Runs, integration debugging, experiments, and direct evidence | GPT-6 Sol | Medium |
| A4 Astra Reviewer | Default independent review for major milestones or persistent failures | GPT-6 Astra | High |
| A4 Grok Reviewer | Optional independent second perspective | Grok 4.7 | High |
| A5 Knowledge | Requested handoffs and concise project documentation | GPT-6 Luna | Medium |

Model availability depends on your Copilot plan and organization policy. A0
and Astra A4 use `model-policy: required`; silent fallback is not the intended
behavior. Repository settings also pin every specialist's model and effort,
matching A0's explicit dispatch policy. A0 uses `gemini-4-argon`, A1/A2 use
`gpt-6.1-sol`, and Astra A4 uses `gpt-6-astra`. These defaults apply to new
assignments; they do not hot-switch running sessions or prove runtime identity.

## How work flows

```text
User
  └─ A0 Lead
      ├─ A1 Theory       research and diagnosis when needed
      ├─ A2 Implementation
      ├─ A3 Experiment
      ├─ A4 Reviewers    only at major closeout or persistent failure
      └─ A5 Knowledge    only for requested durable documentation
```

A0 normally follows this cycle:

1. Inspect only enough context to identify the smallest executable work unit.
2. Send implementation to A2 or execution and evidence collection to A3.
3. Evaluate the actual diff, relevant tests, integration checks, and runtime
   results.
4. Invoke one A4 reviewer only for a major milestone or a blocking error,
   repeated failure, or evidence contradiction that remains after normal
   debugging.
5. Use independent Astra and Grok first passes together only for unusually
   consequential or conflicting cases.
6. Ask A5 for a handoff or durable project note only when one is wanted.

A0 may authorize experiments within the current objective, allowed paths, and
available resource envelope. User approval is still required when execution
changes scope, creates new external spending, exceeds an explicit resource or
time limit, or is irreversible, destructive, or externally consequential.

## Requirements

- A GitHub account with access to GitHub Copilot CLI.
- Git.
- GitHub Copilot CLI installed and authenticated.
- Python 3.10 or newer for hooks and validation.
- `tmux` is optional but useful on remote machines.

GitHub's current npm installation command is:

```bash
npm install -g @github/copilot
```

If you do not want a global install or do not have administrator access, install
the CLI inside this repository instead:

```bash
npm install --prefix .tools/copilot-cli @github/copilot
.tools/copilot-cli/node_modules/.bin/copilot
```

Start the CLI with `copilot`, enter `/login`, and complete authentication. See
the official [Copilot CLI quickstart](https://docs.github.com/en/copilot/get-started/cli-quickstart)
for other installation methods.

## Quick start

Clone this configuration repository:

```bash
git clone https://github.com/wyaaaattwho/copilot-research-team-config.git
cd copilot-research-team-config
```

This is a configuration bundle, not an initialized project control plane.
Before starting A0, provide local `config/projects.json` and the six project
memory documents under `docs/`: `PROJECT_STATE.md`, `HANDOFF.md`,
`DECISION_LOG.md`, `EXPERIMENT_LOG.md`, `THEORY_NOTES.md`, and `FAILURE_LOG.md`.
They must describe the actual authorized project and satisfy the format in
`scripts/research_memory/validate.py`. Keep them untracked; do not copy private
upstream research history. `--add-dir` grants path access but does not create
this registry or state.

The synchronized policies intentionally retain upstream GameAgent governance,
frozen Box boundaries, and the upstream handoff destination in
`.github/copilot-instructions.md`. Review those conventions before reuse.
Do not silently rewrite established contracts to fit another project; resolve
any conflict with the researcher. References to the upstream
`scripts/copilot_team.py` launcher are not installation instructions for this
bundle; the direct CLI commands below do not require that launcher.

Start A0 and grant access only to the project you want the team to work on:

```bash
copilot \
  --model gemini-4-argon \
  --effort high \
  --agent a0-lead \
  --add-dir /absolute/path/to/your-project
```

Then give A0 an outcome-oriented request, for example:

```text
Inspect the target repository and its local instructions. Implement the
smallest useful work package for the current objective, verify it with relevant
tests or real execution, and report the result and remaining risks.
```

The configuration repository remains the CLI working directory, while
`--add-dir` grants access to each target repository. Repeat `--add-dir` when a
task spans multiple repositories:

```bash
copilot \
  --model gemini-4-argon \
  --effort high \
  --agent a0-lead \
  --add-dir /absolute/path/to/application \
  --add-dir /absolute/path/to/benchmark
```

Use absolute paths, especially over SSH, to avoid ambiguity about which project
the agents may access.

## Running in tmux

Create a persistent terminal session:

```bash
tmux new-session -s copilot-team
cd /path/to/copilot-research-team-config
copilot \
  --model gemini-4-argon \
  --effort high \
  --agent a0-lead \
  --add-dir /absolute/path/to/your-project
```

Detach with `Ctrl+B`, then `D`. Reattach later with:

```bash
tmux attach-session -t copilot-team
```

## Autopilot and permissions

Autopilot can continue a multi-step objective without waiting after every model
turn. Tool, path, and URL permissions are separate controls.

An explicit opt-in example is:

```bash
copilot \
  --model gemini-4-argon \
  --effort high \
  --agent a0-lead \
  --add-dir /absolute/path/to/your-project \
  --autopilot \
  --allow-all-tools \
  --allow-all-urls
```

`--allow-all-tools` removes per-tool confirmation and can permit consequential
commands. Use it only in a controlled environment, keep path access narrow, and
review working-tree changes before accepting them. For stricter setups, omit
the allow-all flags and approve individual tools or URLs as needed. See
[Configuring GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/configure-copilot-cli)
for allowlists and denylists.

## Selecting agents directly

Normally A0 delegates to the other roles. You can also select a profile with
`/agent` in an interactive session or start one directly:

```bash
copilot --agent a1-theory --add-dir /absolute/path/to/your-project
copilot --agent a3-experiment --add-dir /absolute/path/to/your-project
copilot --agent a4-reviewer --add-dir /absolute/path/to/your-project
copilot --agent a4-reviewer-grok --add-dir /absolute/path/to/your-project
```

Restart Copilot CLI after changing an agent file so the new definition is
loaded.

## Repository layout

```text
.github/
├── agents/                       # Seven profiles for six roles
├── copilot/settings.json
├── hooks/research-safety.json
├── prompts/start-research-cycle.prompt.md
├── skills/
│   ├── experiment-record/SKILL.md
│   ├── knowledge-capture/SKILL.md
│   └── research-cycle/SKILL.md
└── copilot-instructions.md
contracts/
├── AGENT_REPORT.md
├── BOX_BOUNDARIES.md
└── RESEARCH_RULES.md
scripts/research_memory/
├── __init__.py
├── guard_tool.py
└── validate.py
```

- Agent files define role boundaries, tools, models, and effort levels.
- `copilot-instructions.md` contains rules shared by the whole team.
- `settings.json` records the preferred outer-session model and effort for this
  configuration repository, plus all specialist model/effort pins.
- Contracts define immutable governance, Box ownership, and agent reporting.
- Skills and the prompt describe execution, evidence capture, and handoffs.
- Global and A3/A5 agent hooks invoke `guard_tool.py`; A5 writes are confined
  to this control plane's `docs/`. Hooks are defense in depth, not a sandbox.
- `validate.py` checks configuration and local project-memory formats, not
  semantic truth, authorization, or append-only provenance.

## Validation

After initializing local project state, run:

```bash
python3 -B scripts/research_memory/validate.py
```

In a configuration-only clone, this full control-plane check reports the
intentionally absent six memory documents and `config/projects.json`. Do not
publish private state or weaken the validator merely to suppress those errors.
The hooks themselves need only Python and the shipped support script.

## Adapting the team

- Change `model` and `reasoningEffort` in an agent profile to match models
  available to your account.
- A0 is pinned to Gemini 4 Argon / High. A1 uses GPT-6.1 Sol / XHigh and
  A2 uses GPT-6.1 Sol / High; Astra A4 uses GPT-6 Astra / High.
- Keep profile models, repository subagent settings, and explicit dispatch
  instructions consistent. Do not infer actual runtime metadata from these
  configured defaults.
- Adjust the `tools` list to narrow what a role can do.
- Edit A0's `agents` list if you add or remove specialist profiles.
- Keep project-specific build commands, paths, safety constraints, and project
  memory in the target repository rather than in this portable configuration.

Custom agent files use GitHub's documented `.agent.md` format. See the official
[custom agents reference](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
and [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference).

## Data and security

Do not commit any of the following:

- `~/.copilot` or copied Copilot session state;
- authentication tokens, cookies, or credentials;
- installed CLI dependencies;
- project datasets, experiment artifacts, or private project memory;
- new machine-specific paths or secrets embedded in prompts; the synchronized
  upstream handoff convention is documented above.

Copilot sessions remain local to each machine. Git synchronizes these agent
definitions, not active sessions or conversation history.
