---
name: research-cycle
description: Run a bounded, goal-oriented JoyTwin work cycle under the Organizational Constitution and Engineering Principles.
argument-hint: State the Human/PI objective, question, or work package.
disable-model-invocation: true
---

# Bounded Work Cycle

Use this workflow with `a0-lead`, following
`contracts/ORGANIZATIONAL_CONSTITUTION.md` and
`contracts/ENGINEERING_PRINCIPLES.md`.

1. Read `config/projects.json`, `docs/PROJECT_STATE.md`, and `docs/HANDOFF.md`.
2. Clarify the Human/PI objective and completion criteria.
3. Invoke only needed members:
   - `a1-theory` (`gemini-4-neon`, `high`, `long_context`): only when genuine
     model/mechanism analysis or difficult root-cause diagnosis is needed.
   - `a2-implementation` (`gemini-4-hydrogen`, `high`): simplest authorized
     implementation or bug fix without unapproved rules or complexity.
   - `a3-experiment` (`gemini-4-hydrogen`, `medium`): fair, reproducible real
     evaluation under consistent baselines.
   - `a4-reviewer` (`gpt-6.2-astra`, `high`): independent critique of major
     architectural proposals, important hypotheses, or persistent blockers.
   - `a5-knowledge` (`gemini-4-hydrogen`, `medium`): concise state/provenance
     update in `docs/`, followed by `python3 scripts/research_memory/validate.py`.
4. Stop when completion criteria are met, blocked on Human/PI decision, or cost
   exceeds benefit. Never auto-start the next development cycle without new
   evidence and explicit authorization.
5. Report to Human/PI in 300–500 words answering the 6 required questions.

