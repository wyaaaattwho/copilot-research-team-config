---
name: knowledge-capture
description: Update concise current state and append-only history from direct attributed sources after meaningful changes.
argument-hint: Provide source reports and distinguish researcher status from delegated A0 choices.
disable-model-invocation: true
---

# Knowledge Capture

This workflow must be performed by `a5-knowledge`.

1. Read applicable source reports and use proportionate fields from
   `contracts/AGENT_REPORT.md`.
2. Separate observations, interpretations, researcher instructions/approvals,
   A0 delegated implementation choices, and pending proposals.
3. Refuse to label a research conclusion or requirement researcher-approved
   without direct attribution. Record authorized A0 choices as A0 choices.
4. Update the smallest relevant set of files under `docs/`.
5. Preserve append-only history in all logs; only `PROJECT_STATE.md` and
   `HANDOFF.md` are replaced.
6. Link compact summaries to applicable raw paths, run IDs, and commits. Use
   `unknown` for missing provenance; do not turn unknown into prohibition.
7. Do not record ordinary tool calls or routine bug diagnosis as experiments.
8. Run `python3 scripts/research_memory/validate.py` once after the meaningful
   edit batch.
9. Return a compact report of changed memory files and unresolved gaps.

If evidence conflicts, record the conflict and leave the conclusion unresolved.
Format validation does not prove factual correctness, researcher approval, or
append-only history; compare sources and existing prefixes directly.
