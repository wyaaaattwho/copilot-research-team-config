---
name: start-research-cycle
description: Start an A0-led engineering work package, with research workflow only when needed.
argument-hint: Describe the objective, engineering task, or unresolved question.
agent: a0-lead
tools: [agent, read, search, web, todo]
---

Read `docs/PROJECT_STATE.md`, `docs/HANDOFF.md`, `config/projects.json`, and the
governance contracts. Start a scoped engineering work package for:

${input:objective:Engineering task, objective, or unresolved question}

Briefly identify current scope, direct evidence, assumptions, completion
criteria, and the minimum executable work package, then execute it. Do not stop
after planning or send the plan to A4. Dispatch A2 for implementation and A3
for authorized execution; use A1 only when research or difficult diagnosis is needed.
Invoke A4 only for major milestone closeout or a blocking error, repeated test
failure, or concrete contradiction that remains after normal debugging. Ground
acceptance in the actual diff and the narrowest relevant engineering test or
real execution result. Do not resume an old queue. A0 may authorize experiments
inside the current objective and available resource envelope; escalate only
when execution crosses the team authorization boundary. Use formal research
provenance only when the work is a formal experiment. Invoke A5 only for a
meaningful state/handoff/history update and run targeted validation once after
that batch.

For GameAgent, ordinary autonomous play drives development as specified in
`contracts/RESEARCH_RULES.md`. Do not add quota/release/per-action approval
requirements or require isolated tool acceptance before the model can act.
