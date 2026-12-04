# Agent Report Contract

Return one compact YAML report. Include the required fields and only the
optional fields proportionate to the task.

```yaml
agent_report:
  role: A1 | A2 | A3 | A4 | A5
  task_id: stable-task-identifier
  status: completed | partial | blocked
  model_used: exact externally visible model name, or unknown
  summary: concise plain-language outcome

  # Optional as applicable:
  findings: # For A4 reviews
    - severity: Blocking | Material | Optional | Speculative
      statement: concise finding
      cost_vs_benefit: problem severity vs cost of addressing it
      evidence: direct file path, test output, or run artifact

  records: # Attribute statements accurately
    - kind: human-pi-requirement | human-pi-approval | routine-decision | proposal | hypothesis | fact | deprecated
      statement: concise attributed statement
      source: file path, commit, artifact, or dated instruction

  files_changed:
    - path

  verification:
    - command: exact command or check
      outcome: pass | fail | not-run
      detail: concise result

  open_questions:
    - unresolved issue or decision needed from Human/PI

  git:
    baseline_head: SHA or unknown
    final_status: concise status
    commit: SHA or not-created
```

## Rules

1. Only `Blocking` findings block current work by default.
2. Proposals are never authorizations.
3. Hypotheses are never facts.
4. Historical designs are never mandatory requirements.
5. Use `unknown` rather than inventing any model name, seed, metric, or commit.
