---
name: experiment-record
description: Record fair, single-variable JoyTwin experiment configurations, truthful outcomes, and artifact locations.
argument-hint: Provide an experiment ID or raw result path.
---

# Experiment Record

Use this skill for formal experiments, following
`contracts/ENGINEERING_PRINCIPLES.md` (§08 Scientific Development, §09 Real
Gameplay Matters).

Before execution, capture:
- `E###` identifier and hypothesis or question;
- exact model, environment, baseline, task suite, seeds, and code commit;
- single intended experimental variable;
- immutable raw output path outside `docs/`.

After execution, report truthfully:
- exact launcher/command and real gameplay metrics (success rate, progress,
  latency, failures);
- failures and confounders without hiding negative cases or overclaiming from
  single runs;
- attributed distinction among model capability, input/action issues,
  engineering defects, and stochastic variance;
- raw artifact paths.

Never paste raw logs into `docs/EXPERIMENT_LOG.md`. A5 records concise verified
summaries in `docs/`.

