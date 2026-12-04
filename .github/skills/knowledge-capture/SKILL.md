---
name: knowledge-capture
description: Maintain low-cognitive-load factual state, approved decisions, and active handoffs in docs/.
argument-hint: Provide attributed reports separating Human/PI approvals, facts, hypotheses, and proposals.
disable-model-invocation: true
---

# Knowledge Capture

Performed by `a5-knowledge` under `contracts/ORGANIZATIONAL_CONSTITUTION.md` (§7).

1. Read supplied reports (`contracts/AGENT_REPORT.md`) and direct evidence.
2. Separate Human/PI requirements/approvals, routine decisions, proposals,
   hypotheses, facts, and deprecated designs.
3. Never promote discussion proposals into design requirements, or turn past
   implementation details into future mandatory norms.
4. Mark deprecated designs explicitly as historical so they stay out of active
   context.
5. Update only the minimal necessary files in `docs/` (replace `PROJECT_STATE.md`
   and `HANDOFF.md`; append verified entries to `DECISION_LOG.md`,
   `EXPERIMENT_LOG.md`, `THEORY_NOTES.md`, `FAILURE_LOG.md`).
6. Keep entries concise to reduce cognitive load; link to raw artifacts rather
   than pasting raw logs.
7. Ensure `python3 scripts/research_memory/validate.py` runs once after the batch.

