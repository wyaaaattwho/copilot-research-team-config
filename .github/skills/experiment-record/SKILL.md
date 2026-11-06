---
name: experiment-record
description: Prepare or summarize a formal benchmark, training run, evaluation, ablation, or experiment failure analysis; not for ordinary bug diagnosis.
argument-hint: Provide an experiment ID or raw result path.
---

# Experiment Record

Use this skill only for a formal experiment. Ordinary engineering debugging
uses a normal work package and proportionate evidence. Ordinary GameAgent
play follows `contracts/RESEARCH_RULES.md`; do not make a formal experiment
record, budget or release a prerequisite for the gameplay model to act.

Before execution, capture as applicable:

- ID in the form `E###`;
- hypothesis and prediction;
- model, dataset, checkpoint, seeds, and configuration, marking genuinely
  inapplicable fields rather than inventing values;
- code commit and dirty-tree status;
- immutable output path;
- any researcher-specified limits and A0 authorization, plus researcher
  authorization only if the run crosses the team execution-policy boundary;
  record none/not specified when appropriate instead of inventing quotas;
- success, failure, and stopping criteria;
- known confounders and required controls.

After execution, report:

- exact commands or launcher identifier;
- metrics with units and aggregation method;
- raw artifact paths and external run links;
- failures or deviations;
- interpretation attributed to its author;
- strength of support without promoting the hypothesis to accepted;
- next discriminating experiment, only when one is warranted.

Never paste raw logs into `docs/EXPERIMENT_LOG.md`. A5 performs the durable
memory update after A0 supplies the completed report and decision status.
