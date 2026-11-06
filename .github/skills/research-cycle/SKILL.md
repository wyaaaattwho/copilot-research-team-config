---
name: research-cycle
description: Deliver a scoped engineering work package from current state, adding theory, execution, review, and durable capture only in proportion to need.
argument-hint: State the objective, engineering task, or decision to advance.
disable-model-invocation: true
---

# Engineering Work Package

Use this workflow with `a0-lead`.

For GameAgent, use the ordinary-play strategy in `contracts/RESEARCH_RULES.md`.
Do not turn scope definition into invented quotas or ordinary gameplay into
mandatory pre-model preparation and formal experiment ceremony.

1. Read `docs/PROJECT_STATE.md`, `docs/HANDOFF.md`, and
   `config/projects.json`.
2. Identify current scope, objective, constraints, completion criteria, and the
   smallest executable work package. Do not stop after restating or planning it.
   Old queues are not authorization.
3. Invoke A1 only when mechanism analysis, design, or difficult diagnosis adds
   value. Do not demand a hypothesis/control for routine engineering.
4. Invoke A2 for bounded implementation or repair with explicit model
   `gpt-6.1-sol` and fixed High effort. Do not raise effort without a new
   researcher instruction; leave already-running assignments unchanged.
5. Invoke A3 for authorized end-to-end debugging or evidence collection.
   Require formal experiment ID/provenance only for actual experiments. A0 may
   authorize runs inside current scope and the available resource envelope;
   escalate only when a run crosses the authorization boundary in the team
   execution policy.
6. Invoke A4 only for major milestone closeout or a blocking error, repeated
   test failure, or concrete contradiction that remains after normal debugging.
   Never pre-review a plan. Use one reviewer by default; reserve independent
   Astra (`a4-reviewer`, explicit `gpt-6-astra` / High) and Grok review for
   unusually consequential or conflicting cases. Never let Astra inherit the
   Gemini A0 model.
7. Integrate the result using the actual diff and the narrowest relevant test
   or real execution evidence. Broaden checks only when a failure, later change,
   cross-subsystem impact, or concrete contradiction justifies it. Escalate
   only decisions outside delegated scope.
8. Invoke A5 only for meaningful state, decision, experiment, failure, or
   handoff changes. Run targeted validation once after the edit batch.

Never ask A5 to infer researcher approval or a conclusion from apparent
consensus. Passing tests or source acceptance is not objective completion.
