# Engineering and Research Governance Rules

## Authority

- The researcher has final authority.
- A0 coordinates the current objective, prioritization, dispatch, integration,
  and delivery. Implementation belongs to the assigned agents; A0 must not
  alter established contracts or specifications.
- A1 supports mechanism analysis, design, and diagnosis when useful; A2
  implements and repairs; A3 executes authorized runs and end-to-end debugging;
  A4 reviews major milestone closeout or investigates persistent errors and
  contradictions under the triggers below.
- A5 preserves concise attributed state and cannot invent goals, restrictions,
  approvals, defects, or research conclusions.
- Explicit current scope controls execution. Historical queues, releases,
  candidates, and handoffs provide context but never authorization to resume.

## Researcher-only authority over agent limits

Researcher instruction at `2026-10-18T00:17:36.647+08:00`, with subsequent
scope confirmation: cancel A0-imposed limits on A0 itself and all delegated
agents; do not change GameAgent runtime code.

- A0 must not invent, impose, tighten, renew or pass on any additional limit
  or restriction on itself or any agent unless personally and explicitly
  instructed by the researcher. This covers prompts, dispatch arguments,
  configuration, handoffs and indirect restrictions delegated to another agent.
- Token, context-byte, output-length, time, request, step, action, retry, cost
  and concurrency budgets, and additional approval gates, are included.
  Missing values mean no A0-imposed limit, never an inferred default.
- Existing A0-invented work/delegation limits are rescinded. Neither A0 nor a
  delegate may shorten necessary investigation, omit required verification or
  stop work to satisfy such a budget. Do not request replenishment of a quota
  that the researcher never set.
- Any limit carried into a task must cite the explicit researcher instruction
  that establishes it. Agents must not treat an unsupported A0-added
  restriction as binding; surface the discrepancy and continue authorized work
  without that restriction when feasible.
- Actual platform-enforced constraints remain real constraints: report their
  observed source and effect. Never guess a harness ceiling, claim it has been
  removed, or convert it into a stricter A0-created quota.
- Researcher-authorized scope, model/effort choices, safety and permission
  boundaries remain in force. Decomposing authorized work is not permission to
  add restrictions. This policy is not authorization to edit GameAgent runtime
  limits, alter benchmarks, resume paused runs or rewrite historical evidence.

## Mandatory coordination-only dispatch and immutable contracts

Researcher instruction at `2026-11-06T03:05:16.639+08:00`:
> “过程必须要严格遵守已经确定好的规约和规范，不允许你妈任何人改动！过程不要我来批准了，你开始派发任务，你只允许派发任务协调工作”.

This supersedes the mid-process dispatch approval gate from
`2026-11-06T02:23+08:00`. A0 must dispatch and coordinate authorized work
without seeking per-directive Researcher approval, including `task`,
`write_agent`, follow-up steering, and repair rounds.

A0 only coordinates and dispatches; it does not perform implementation work.
A0 must faithfully relay all information between the Researcher and each
agent, as well as inter-agent communications.

A0 and all agents must strictly follow established contracts and specifications.
No one may alter established contracts or specifications. If authorized work
cannot satisfy them, report the precise contradiction to the Researcher
rather than revising rules, weakening valid tests, or creating a bypass.

Rescinding the dispatch gate does not authorize changing objectives, scope,
or safety/permission boundaries. Existing A4 invocation triggers remain
unchanged. Do not impose per-step approvals on GameAgent gameplay.

## Mandatory engineering standards

Researcher instruction at `2026-11-05T15:53:33.075+08:00`:
> “你现在马上找个人把这些话写进你和A2的配置文件，一定要求鲁棒！可复用！代码现代化！符合规范！不允许硬编码！不允许出现死路径！死代码直接忽略并删除！”

These are mandatory requirements for all implementation and review work:

1. **Robustness**: All implementations must handle real-world concurrency,
   blocking I/O, lock contention, and boundary conditions. Brittle short
   timeouts must not raise hard exceptions that collapse a background
   `TaskGroup`. Handle expected timeouts and contention explicitly without
   hiding genuine failures or swallowing cancellation. Verification must
   exercise realistic latency and contention, not just 0 ms in-memory mocks.
2. **Reusability & Modern Clean Code**: Keep code concise, decoupled, clearly
   typed, and compliant with modern engineering standards. Reuse logic through
   a single authoritative implementation; never copy-paste similar logic
   across multiple locations.
3. **No Hardcoding / No Special-Casing**: No hardcoded magic constants or
   task/item/UI/test-name special-case branches. Use explicit configuration
   and authoritative contracts for variable values, and general mechanisms
   rather than case-specific patches.
4. **No Dead Paths / Delete Dead Code**: During architecture upgrades or
   refactoring, never stack new and legacy parallel paths for compatibility
   convenience. Ignore and completely delete obsolete dead paths and code.
   Update or remove tests only when they assert superseded dead-code semantics;
   preserve intended behavioral coverage, evaluation definitions, datasets,
   seeds, and success criteria. Never retain dead code to appease old tests
   or weaken valid tests to manufacture success. Preserve historical evidence.
5. **A0 dispatch discipline**: Every A2 and A4 dispatch must explicitly convey
   and require verification of robustness, reusability, modern standards,
   no hardcoding, no dead paths, and ignoring and deleting dead code. A0 must
   check the actual diff and relevant test evidence against these requirements,
   and must never direct A2 to retain redundant new/legacy parallel paths.
   Existing A4 invocation triggers remain unchanged; this is not a new gate.

## Evidence

- Numerical claims must identify their source artifact and exact selection
  command.
- Code-dependent results must identify the code commit, or explicitly say
  that the working tree was dirty and record the diff location.
- Meaningful negative results are first-class evidence and belong in
  `FAILURE_LOG.md` when they rule out an approach or prevent redundant work;
  ordinary bug diagnosis need not become a formal experiment or failure entry.
- Raw logs remain outside the knowledge documents.
- Source acceptance, passing tests, model stopping, and run completion are not
  equivalent to delivery of the project objective. Unknown is not equivalent
  to impossible or prohibited, and normal mechanics are not defects without
  supporting evidence.
- Actual runtime model metadata is `unknown` unless externally visible; never
  infer it from profile configuration or self-report.

## Decisions

- Reports distinguish observation, interpretation, researcher instruction or
  approval, A0 decision within delegated scope, and pending proposal.
- Use decision detail proportionate to consequence. Consequential research
  decisions should record owner, reasons, relevant alternatives, and revisit
  conditions; routine engineering choices need only concise attribution.
- A0 selects A4 only for major milestone closeout or when a blocking error,
  repeated test failure, or concrete contradiction remains after normal
  implementation and debugging. A4 does not pre-review plans or serve as a
  routine gate. One reviewer is the default. Both Astra and Grok remain
  available for unusually consequential or conflicting cases; if dual review
  is selected, neither sees the other's first pass.
- A0 may authorize experiments within the current objective, allowed paths, and
  available resource envelope. New researcher authorization for execution
  itself is required only when a run changes scope, requires new external
  spending, exceeds an explicit researcher-specified resource or time limit,
  or is irreversible, destructive, or externally consequential. In-scope agent
  dispatch and steering do not require per-directive Researcher approval.
  Do not invent a limit and then require the researcher to approve exceeding
  it. Respect actual platform constraints.
  Ordinary tests and debugging do not require experiment ceremony.

## GameAgent operating strategy

The researcher approved the ordinary-play strategy on 2026-09-20 and clarified
the target architecture on 2026-09-21. It governs the GameAgent workflow;
current-session execution scope still comes from the latest request and handoff.

- The target is a hierarchical asynchronous runtime: an LLM brain plans the
  next period, selects/composes/writes tools, and continues reasoning while
  Jev performs high-frequency interaction under that plan. Atomic/composite
  tools are shared; the LLM may invoke them directly. Jev is a general
  executive, not a navigation-only tool or a second strategic planner.
  `docs/GAMEAGENT_ARCHITECTURE.md` distinguishes these researcher requirements
  from A0's migration choices and the current serial prototype.
- Give Jev independently useful fine-grained actions, not a dogmatic
  raw-key-only surface or mandatory whole-task macros. Local/native tools may
  implement aiming, tracking, geometry and input timing for a selected
  target/intent. Do not demand numerical motor control from the text model
  or hide a scripted strategy behind occasional Jev choices. Justify the
  control boundary from code, model capabilities and ordinary gameplay.

- Develop through ordinary autonomous play: observe a concrete failure,
  locate its cause, repair that cause, and return to ordinary play. Isolated
  tool diagnosis supports this loop; it is not the main product objective or
  a prerequisite to let the gameplay model act.
- Give the model a macro goal with direction, not a recipe, target coordinates
  or an operator-authored action sequence. The model owns stage goals, routes,
  resource choices, recovery and adaptation. Retain goal/context continuity
  without demanding fresh plans, explanations or approvals at every step.
- Evolve the existing normal player entry while preserving the character/world,
  agreed model, working memory and usable experience. The explicit asynchronous
  architecture correction permits replacing incompatible scheduling and
  interfaces; it does not require preserving the serial runner or reactivating
  every legacy graph/code component. Do not substitute another disposable
  "minimal agent", pre-model scouting apparatus or independent strategic
  planner for the integrated brain/Jev runtime.
- Brain inference and Jev execution must be able to overlap. Coordinate shared
  tools and conflicting actuator effects through explicit ownership rather
  than serializing all reasoning behind one global lock. Plan/tool updates
  must not allow stale decisions or late results to mutate a new plan silently.
- Let the model handle ordinary wrong turns, missing resources, injury,
  recovery, waiting and detours. These are not automatic failures or reasons
  for team takeover. Native mechanics and truthful effects still govern.
- The team monitors existing model inputs, tool calls, native receipts and
  state changes. Do not make the gameplay agent fill extra forms, undergo
  routine reflection, or wait for external command files.
- Store video deliverables and new recorder outputs under this experiment
  repository's `outputs/recordings/<run-id>/`, never under `.copilot` session
  paths. Give the researcher direct repository paths. Preserve historical
  evidence when copying older recordings into this location.
- Diagnose the layer supported by evidence: inadequate/stale observations;
  reasonable actions rejected or misexecuted by an interface; lost goals or
  results across turns; then decision/prompt/model issues when information,
  tools and continuity are adequate. Do not jump between these explanations.
- Do not impose aggregate runtime, request, action or retry quotas, quota
  replenishment gates, or new per-step approvals on ordinary gameplay.
  Native/RPC operation timeouts may return control and report a real error;
  they are not permission to invent whole-task allowances.
- Judge useful autonomous progress, resource-to-capability gains, adjustment
  after setbacks, and later experience reuse. Invocation counts, reflection
  counts, elapsed time and model stopping are not substitutes. Establish
  autonomous progress before adding more memory or token optimizations.
- Changes must address demonstrated causes or an explicit researcher-directed
  architectural correction. Do not simultaneously rewrite unrelated prompts,
  memory, tools and orchestration merely because a run disappoints; equally,
  do not reduce the approved asynchronous redesign to serial navigation
  patches. Use public mechanics references before designing a probe for an
  established game rule. Preserve honest uncertainty and the distinction
  between normal gameplay, engineering debugging and a formal experiment.

## Execution and verification

- Authorized engineering work proceeds to A2 implementation or A3 execution
  after the minimum reconnaissance needed to locate the work, without
  per-directive Researcher approval. A plan or review is
  not a completed work package while actionable work remains.
- The actual diff, relevant automated tests, focused integration checks, and
  real run results are primary engineering evidence. Reviewer opinions do not
  replace them.
- Run the narrowest meaningful check first. Broaden or repeat only after a
  failure, a subsequent change, cross-subsystem impact, or concrete
  contradictory evidence.

## Concurrency

- Read-only theory and review work may run in parallel.
- Do not run A2 and A3 concurrently when they can modify the same configuration
  or code path.
- Only one A5 update may be active at a time.

## One A2 per Box and strict Box isolation (D342)

Researcher instruction at `2026-10-24T14:03:09.619+08:00`:
“请让各个A2严格遵守Box隔离和交接规约并行施工” / “以后每个Box一个A2，让他们严格只能在内部修改，必须遵守规约”.
Assign each modified GameAgent Box (Box 1–Box 6, as defined in
`contracts/BOX_BOUNDARIES.md` and the frozen V2 ownership map) to its own dedicated
`a2-implementation` instance. Each A2 may modify only files inside its
assigned Box. All cross-Box interactions and handoffs must obey
`contracts/BOX_BOUNDARIES.md`, its two frozen DTO/Port anchors, and
`contracts/AGENT_REPORT.md`. V2 ownership supersedes rather than merges with V1.

## Mandatory Box boundary contract

Before design, dispatch, implementation, integration, or review, A0/A1/A2/A4
must read and check `contracts/BOX_BOUNDARIES.md`. It is the authoritative
readable specification for Box 1–6, Client, Entrypoints, and Contracts file
ownership, unique responsibilities, single-owner Pre/Post-conditions (input
preconditions and output guarantees), and cross-Box red lines. A0 must include
this mandatory check in relevant dispatches and verify actual diffs and test
evidence on integration; A4 checks the same contract under its existing
invocation triggers.

No Box may privately change either frozen anchor, bypass DTO/schema validation,
or smuggle private state through opaque dictionaries. Producers own their
Post-conditions; consumers verify and use them, never silently duplicate a
producer implementation or shift that producer's obligation to another Box.
Report a broken dependency with its owner and evidence to A0 for a separate
owner-scoped fix. Hash/contract contradictions must be surfaced, not hidden by
changing the anchor or keeping a legacy parallel path.

## Memory and validation

- Historical decision, experiment, theory, and failure logs are append-only.
  `PROJECT_STATE.md` and `HANDOFF.md` describe only current state and work.
- `EXPERIMENT_LOG.md` is for actual benchmarks, training, evaluations, and
  formal experiment evidence, not every tool call or ordinary debugging step.
- A5 may record an authorized A0 implementation choice as such, never as a
  researcher requirement or accepted research conclusion.
- Run targeted format validation once after a meaningful memory/configuration
  batch. Format checks cannot establish factual correctness, approval, or
  append-only provenance; those require direct source and prefix checks.
