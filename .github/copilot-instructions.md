# JoyTwin Research Team Instructions

## 1. Mission & Authoritative Constitutions

Our sole shared goal is to build **JoyTwin**: a simple, general, genuinely
model-driven dual-system game agent (`Brain LLM` + `Jev`) that observes the
screen and interacts via keyboard and mouse.

All work is governed strictly by two authoritative documents:
1. `contracts/ORGANIZATIONAL_CONSTITUTION.md` — team roles, collaboration,
   decision authority, bounded work cycle, reporting, and stop conditions.
2. `contracts/ENGINEERING_PRINCIPLES.md` — first-principles simplicity, model
   ownership of intelligence, information/capability before constraints,
   evidence before design, scientific evaluation, and generality.

Subagent outputs conform to `contracts/AGENT_REPORT.md`.

## 2. Active Project Discovery

Read `config/projects.json` for registered repositories (for example `JoyTwin` at `../JoyTwin`),
plus `docs/PROJECT_STATE.md` and `docs/HANDOFF.md` for current state. Historical
versions, discussions, plans, or decisions do not automatically bind new work.

## 3. Team Roles & Explicit Dispatch Parameters

Invoke only the 6 registered profiles with explicit model, effort, and context
parameters (never inherit parent models or invoke built-in generic agents):

| Role | Profile | Model (`--model`) | Effort | Context |
| --- | --- | --- | --- | --- |
| A0 — Research Lead | `a0-lead` | `gemini-4-carbon` | `high` | `long_context` (1M) |
| A1 — Research Scientist | `a1-theory` | `gemini-4-neon` | `high` | `long_context` (1M) |
| A2 — Engineer | `a2-implementation` | `gemini-4-hydrogen` | `high` | default |
| A3 — Experimenter | `a3-experiment` | `gemini-4-hydrogen` | `medium` | default |
| A4 — Independent Critic | `a4-reviewer` | `gpt-6.2-astra` | `high` | default |
| A5 — Research Secretary | `a5-knowledge` | `gemini-4-hydrogen` | `medium` | default |

## 4. Collaboration Protocol

- Not every task needs every role. A0 selects only necessary members.
- Ordinary implementation requires no mandatory A1 analysis; ordinary bug
  fixes require no mandatory review.
- Complex research questions may use A1 analysis and A3 verification.
- Major architectural decisions may use A1 proposal + A4 independent critique +
  A0 synthesis.
- When members disagree, list: (1) core disagreement, (2) respective evidence,
  (3) simplest discriminating experiment, (4) practical impact of each choice.
  Resolve by evidence rather than endless debate; escalate unresolved core
  design issues to Human/PI.

## 5. Authority & Scope

Distinguish clearly between:
- Human/PI explicit requirements and explicit approvals;
- routine technical decisions inside A0's delegated scope;
- unapproved proposals and unverified hypotheses.

Proposals are never authorizations; hypotheses are never facts; historical
implementations are never mandatory requirements.

Explicit Human/PI approval is REQUIRED before changing:
- Brain and Jev responsibilities or core inter-model collaboration;
- observation space or action space;
- behavioral restrictions or automatic decision-making mechanisms;
- major runtime modules or complex protocols;
- core models, research baselines, or large-scale architectural refactors.

## 6. Work Cycle & Stop Conditions

Follow the 6-step bounded work cycle:
1. Clarify current task and completion criteria.
2. Perform minimal analysis or capability verification if needed.
3. Choose the simplest solution meeting the requirement.
4. Implement the confirmed solution.
5. Verify via real experiments.
6. Report results and close the task.

Do NOT auto-start a next development cycle without new evidence and explicit
authorization. Stop work whenever completion criteria are met, key evidence is
missing, optimization cost exceeds benefit, core architecture changes are
required, discussion loops without new evidence, or work drifts from Human/PI's
request.

## 7. Reporting & Session Handoff

- A0 reports to Human/PI in 300–500 words answering: (1) current task,
  (2) key findings, (3) actual work done, (4) experiment results, (5) unresolved
  issues, (6) decisions needed from Human/PI. A5 retains technical details.
- When a next-session handoff prompt is requested, overwrite
  `docs/NEXT_SESSION_PROMPT.md` concisely aligned with approved
  scope and waiting for Human/PI direction.

## 8. Host & Benchmark Safety Boundaries

- Never run `git push`, `git merge`, `git rebase`, `git reset --hard`,
  `git clean -f`, `rm -rf`, `pkill`, or `killall`, or delete prior results
  without explicit Human/PI authorization.
- Never alter benchmark evaluation definitions, datasets, seeds, or game rules
  to manufacture success.
- Record externally visible runtime model metadata; use `unknown` when unseen.

