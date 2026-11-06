# Agent Report Contract

Return one compact YAML report. Include the required identity fields and only
the optional fields that apply; omit or use `not-applicable` for the rest. Do
not include raw command logs or hidden reasoning.

```yaml
agent_report:
  role: A1 | A2 | A3 | A4 | A5
  task_id: free-form stable identifier
  status: completed | partial | blocked | disputed
  model_used: exact model name if known, otherwise unknown
  summary: concise outcome

  # Optional as applicable:
  files_changed:
    - path

  verification:
    - command: exact command or check
      outcome: pass | fail | expected-fail | not-run
      detail: concise result

  evidence:
    - kind: observation | interpretation | researcher-instruction | researcher-approval | a0-delegated-decision | pending-proposal
      statement: concise attributed statement
      source: path, command result, message timestamp, URL, or artifact ID
      commit: Git SHA, dirty-working-tree, unknown, or not-applicable

  risks:
    - unresolved risk, assumption, confounder, or behavior worth review

  next:
    - bounded follow-up or dependency

  git:
    baseline_head: SHA or unknown
    baseline_status: concise status or not-applicable
    final_status: concise status or not-applicable
    commit: SHA or not-created
```

## Rules

1. Separate direct observation from interpretation and attribute instructions,
   approvals, delegated A0 decisions, and proposals to the correct owner.
2. An A0 implementation choice is not a researcher requirement or accepted
   research conclusion. Never promote status without a direct source.
3. Use `unknown` rather than inventing a seed, commit, metric, runtime model, or
   restriction. Profile configuration and self-report do not prove runtime
   model metadata.
4. Numerical and code-dependent claims require direct source evidence and code
   state where applicable. Preserve disagreement and failed checks.
5. Engineering reports may be only a summary, changed files, checks, Git state,
   and remaining risk. Formal experiment reports may include run IDs, metrics,
   seeds, artifacts, and confounders as applicable.
