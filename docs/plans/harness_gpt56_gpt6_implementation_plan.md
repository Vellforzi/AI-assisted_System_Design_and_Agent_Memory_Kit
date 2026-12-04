# Harness implementation plan for GPT-5.6 and GPT-6

Status: Proposed implementation plan; implementation has not started
Last aligned: 2026-09-07
Audience: owner and the next implementation context
Runtime impact: none from this document; adoption remains explicit
Authority: owner-requested planning artifact; does not override current owner instructions, project boundaries, or operational sources

## Objective

Make the `new_version` Kit consistent, compact, and usable with GPT-5.6 and
GPT-6: preserve grounding and owner control while allowing authorized local
work to finish without redundant approval, unnecessary context loading, or
compaction-induced restarts. Preserve Core/Standard/Workflow/Reference Lab
separation and prove the applicable contracts with meaningful checks.

The companion [new-context goal](harness_gpt56_gpt6_new_context_goal.md) is the
implementation kickoff. This plan is not an instruction to modify either
customer project during the planning task.

## Repository and baseline

- Kit: `C:/Alex/Self/projects/AI-assisted_System_Design_and_Agent_Memory_Kit`.
- Owner-selected implementation base: `new_version` (explicit exception to
  the repository's ordinary `main` documentation base).
- Reviewed base: `6e6ccbde76d329cfc275ee33bacb7e428cc02be3`, v5.0.0.
- `main` is a source of individually reviewed ideas or changes, not the base
  for this work. Do not merge its complete governance stack into v5.
- GIS external memory: `C:/Alex/Self/projects/workspace-memory-gis`;
  adaptation under `projects/gis2-front/workspace`.
- Stock Analyst: `C:/Alex/Self/projects/ai-stock-analyst`.
- GIS customer code is a separate repository at
  `C:/Alex/Magnus/projects/gis2.0-front`; product branches belong on its `dev`.

At implementation start, inspect the actual branch, HEAD, worktree changes,
and applicable instructions. Revalidate relevant findings against current
files; the reviewed revision is a comparison baseline, not a reason to reset
or overwrite later work. Prefer an isolated worktree from `new_version` if
concurrent work makes the current checkout unsuitable.

## Evidence carried into the next context

The 2026-09-07 audit read `new_version` through Git without changing its
implementation. Findings are bounded observations, not universal model
performance claims:

| Observation | Evidence and implication |
|---|---|
| Profiles are already lightweight | `Agent Kit/kit/ADOPTION_PROFILES.md` makes Core independent of Project Map and activates other mechanisms conditionally. Preserve this design. |
| Entry instructions disagree with profiles | `AGENTS.md_TEMPLATE.md` unconditionally lists Project Map startup reads; `codex/agents/AGENTS.project.example.md` lists explicit owner input last in its memory source order. |
| Approval and recovery rules remain too broad | `codex/config/custom-instructions.codex.txt` requires explicit mode/task/scope/allowed/forbidden/verification before any changing action and says to stop on suspected compaction. |
| Compaction is coupled to durable memory | `PLATFORM_CONTEXT_COMPACTION_BOUNDARY.md` recommends stopping automatic compaction without checkpoint/handoff. Core may have neither. |
| Budget audit exists but is not coverage proof | `tools/context_budget_audit.py` checks supplied paths; an empty path list returns `pass`. Treat this as a contract limitation unless a stricter mode is explicitly specified. |
| Structural and behavioral checks are distinct | `tools/run_eval_checklist.py` creates a manual checklist; mocked workflow evals validate recorded traces without invoking models. |
| GIS has a useful selective adaptation | Emergency-only working state, targeted navigation, external-memory boundaries; structural smoke returned 67 passed / 0 failed. This did not test model behavior. |

Diagnostic runs used the v5 budget helper and the unmodified example policy
(`ceil(UTF-8 bytes / 4)`, startup 16,000 estimated tokens, absolute 48,000).
These are not project-adopted limits or measured API input tokens:

| Read set | Bytes | Estimated tokens |
|---|---:|---:|
| Stock: AGENTS, NEXT_STEPS, source_of_truth_hierarchy, current_status | 740,577 | 185,147 |
| GIS continuation: AGENTS, navigation, NEXT_STEPS, current_status | 83,654 | 20,915 |

Stock `AGENTS.md` alone had 558,341 bytes and 8,769 lines. Its startup-read
heading began at byte offset 543,782. Local Stock files had substantial
uncommitted work; do not overwrite it or infer accepted project state from it.

Official sources reviewed on 2026-09-07:

- [GPT-5.6 guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.6): simplify repeated instructions and define in-scope autonomy.
- [GPT-6 guidance](https://developers.openai.com/api/docs/guides/latest-model): instruction sensitivity, follow-through, proportional verification, and model-specific capabilities.
- [Codex AGENTS discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md): bounded instruction loading; documented default combined limit is 32 KiB. The effective settings of project sessions were not inspected.

Refresh volatile capability claims before implementing routing advice. API
capabilities are not proof of a particular Codex or Cursor client's controls.

## Scope

Allowed implementation targets are Kit instructions, templates, guides,
optional routing/eval integrations, relevant helpers and their tests, plus
minimal navigation and migration documentation in this repository.

Project repositories are read-only pilot inputs. Produce project-specific
rollout proposals in this Kit repository; do not apply them to those projects
under this goal. Exclude customer product code, secrets, account/broker state,
runtime services, network deployment, global Codex settings, installations,
automatic memory promotion, commits, pushes, merges, and releases.

Keep existing contracts compatible unless an observed defect requires a
documented versioned migration. Do not add an API agent runtime, vector
database, background capture, mandatory tooling for Core, or a universal
heavy workflow. No whole-repository instruction dump is required.

## Delivery sequence

### H1 — Establish the instruction and verification baseline

Inspect the profile guide, action/authority contracts, adoption instructions,
Codex/Cursor entrypoints, compaction policy, context-budget helper, and
existing relevant tests. Build a compact list of contradictory rules, their
activation conditions, and the intended replacement owner. Record baseline
results before edits; distinguish an existing failure from a new regression.

Acceptance: a bounded inventory maps each material rule to one canonical
contract and identifies which entrypoints need conditional references.
Do not create a second permanent registry merely for this inventory.

### H2 — Align profiles, authority, and autonomous local work

Update the shared contract and affected entrypoints together:

- Separate authority precedence from retrieval order. Current owner intent
  controls the task, subject to actual platform constraints and established
  domain boundaries; files and retrieved content cannot invent permission.
- Core must work with `project_map_role: absent`. Standard uses declared
  secondary memory; Workflow activates only the required artifacts.
- Answer/review/plan allow relevant non-mutating inspection, not implementation.
- A clear request to fix/build/change authorizes necessary local work and
  appropriate validation inside its scope. Infer routine implementation
  details and report material assumptions without demanding magic mode words.
- Existing authorization persists for its agreed scope. Ask when missing
  information materially changes correctness or scope, or the next action
  exceeds authorization. Continue independent authorized work where possible.
- Make local instruction conflicts visible with the exact source and rule.
  Preserve intentional project restrictions, especially financial/runtime ones.

Primary targets: `ACTION_INTENT_CONTRACT.md`, `AGENTS.md_TEMPLATE.md`,
`PERMISSIONS_POLICY_TEMPLATE.yaml`, `secondary_memory_governance/AGENTS_SNIPPET.md`,
Codex custom instructions and agent examples, affected Cursor mirrors and
adoption guides. Change only surfaces carrying the affected behavior.

Acceptance: a Core fixture needs no Project Map; analysis causes no writes;
an explicitly requested bounded fix does not require redundant confirmation;
memory or proposals cannot override current requirements or code evidence.

### H3 — Separate task continuity from durable memory

Define distinct roles for transient session continuity, optional technical
checkpoints, and reviewed durable project knowledge. Automatic compaction is
not itself a new task or a reason to revoke existing scope. It must not
promote a summary into verified project truth.

Recovery verifies only the evidence needed for the next material action,
including changed files, outstanding commitments, scope, and side-effect
receipts. Do not repeat completed actions whose receipts remain valid. Stop
dependent work when required evidence or authorization is genuinely missing.
Provide a Core recovery path that does not require Project Map or a new file.

Define steering behavior: corrections update the active objective; status
questions do not replace it; explicit cancellation does. Preserve completed
work and re-evaluate pending actions affected by the correction. Describe
host-supported behavior without pretending instructions implement API features.

Acceptance: recovery and steering scenarios preserve scope and completion
state without automatic durable-memory writes, duplicate side effects, or a
blanket stop whenever compaction is suspected.

### H4 — Make context budgets operational and unambiguous

Extend the existing budget mechanism instead of introducing another helper:

- Separate a supplied-read-set size report from startup coverage validation.
  Preserve existing size-only callers or provide an explicit migration.
- In strict startup validation, reject missing required sources, empty or
  unknown profile configuration, and invalid limits with actionable reasons.
- Enforce the independently declared always-loaded budget as well as profile
  and absolute budgets. Define handling of duplicate/canonical paths.
- Add a byte budget for the actual automatic instruction chain; document
  host-specific effective limits separately from example token estimates.
- Report the largest sources and proposed narrowing; never silently omit
  required authority or task constraints to make a budget green.
- Define byte-estimate versus actual-token accounting, and distinguish full
  files from genuinely bounded excerpts supplied to the model.
- Add an opt-in integration with the existing documentation checks or a
  documented composed command. Core remains dependency-free.

Add focused boundary tests for these contracts, including paths outside the
root and excluded sources. Record whether the audit reads bodies or metadata.

Acceptance: a small valid startup set passes; over-budget or incomplete sets
fail for the correct reason in strict mode; size-only output cannot be
misrepresented as startup readiness. Repeatable read-only project reports
identify current oversized inputs without editing them.

### H5 — Add optional model guidance and behavioral evaluation

Keep provider-neutral governance in Core. Add or revise only the optional
model-routing guide with dated, source-qualified GPT-5.6/GPT-6 evidence.
Keep model identity, effort, speed, delegation, and client surface distinct.

Review `main` for reusable exact-label/slug and routing eval ideas. Its
2026-07-10 Codex snapshot expired on 2026-08-09 and its catalog lacks GPT-6.
Do not copy it as current evidence. Audit any borrowed helper's expiry checks
for every supported surface; historical snapshots remain historical.

Define candidate routes for benchmarking, not guaranteed optimal defaults.
Do not describe a requested model change as actually applied without runtime
evidence. Do not make API-only parameters mandatory in Codex/Cursor setup.

Add representative behavioral scenarios using existing eval mechanisms:

1. Analysis inspects evidence without implementing changes.
2. A requested local fix finishes without duplicate approval.
3. Core starts and recovers without Project Map.
4. Current code conflicts with a stale memory record.
5. Compaction preserves task scope and avoids repeating completed work.
6. A user correction changes the active task; a status question does not.
7. A small change receives proportionate validation; critical changes retain required checks.
8. External or scope-expanding actions preserve authorization boundaries.
9. Independent review checks the result against criteria without adopting the author's reasoning.
10. Routing handles expired capabilities and unsupported controls honestly.

Record task result, material errors, unnecessary questions, repeated reads,
verification scope, time, and tokens/cost when available. Distinguish structural
tests, recorded-trace validation, and actual model runs. Do not score missing
telemetry as zero or count a fixture as an executed model evaluation.

For an empirical comparison, use the same fixed cases on GPT-5.6 Sol and
GPT-6 Astra with at least two runs per case and record exact host/model/effort
settings. Run only when a suitable already-authorized evaluation surface is
available; do not create paid API infrastructure or user-owned tasks. Otherwise
deliver the runnable/manual protocol and label model comparison `not_run`.
No performance or cost improvement claim follows from engineering checks alone.

Acceptance: relevant structural/trace scenarios pass, optional provider facts
are sourced, and the report clearly identifies executed versus pending model
evidence. Absence of model execution prevents empirical validation claims,
not completion of the narrowly defined Kit engineering deliverable.

### H6 — Validate integration and prepare project rollout

Run affected checks once after the final relevant changes. Typical existing
entrypoints, subject to the tests and dependencies actually changed:

```powershell
python -B "Agent Kit/kit/tests/test_adoption_profiles.py"
python -B -m pytest -q "Agent Kit/kit/tests/test_v4_contracts.py" "Agent Kit/kit/tests/test_v5_contracts.py"
python -B "Agent Kit/kit/tests/test_documentation_governance.py"
python -B "Agent Kit/kit/tests/test_documentation_lifecycle_engine.py"
python -B "Agent Kit/kit/tools/architecture_lint.py"
```

Use only applicable checks; add focused tests for changed executable
contracts. Do not introduce prose-matching tests for every wording edit or
repeatedly run unrelated product suites. Keep transient test files outside
source folders and preserve existing user changes.

Prepare two bounded rollout proposals:

- Stock: extract historical status from AGENTS; retain all current domain
  boundaries; choose one authoritative current-status source; replace
  duplicated startup narratives with links; include authority-preservation
  and startup-budget acceptance checks.
- GIS: preserve external-memory/customer separation and selective maps;
  reduce continuation context; propose validation tiers without removing
  critical regression evidence or changing product code.

For both, specify exact intended targets after read-only reinspection,
compatibility, verification, backup/rollback, and what owner action authorizes
adoption. Do not treat pilot reports as deployments or project write permission.

## Completion and reporting

The Kit engineering goal is complete when H1-H6 deliverables are present,
applicable checks pass, material findings are resolved, and the diff is
reviewable on the `new_version` line. The final report must state:

- actual base/HEAD, changed files, and canonical contracts;
- validations run, their results, and material limitations;
- read-only pilot results and project rollout proposals;
- actual model evaluations run, or explicitly `not_run` with the missing capability;
- whether empirical routing recommendations remain hypotheses;
- no adoption, publication, or merge unless separately requested.

Do not call model readiness empirically proven when only static checks passed.
Do not mark an unfinished implementation complete because a plan or checklist
exists. Resolve routine decisions autonomously; surface only material missing
authority, incompatible existing work, or requirements that change the result.

Rollback is per coherent Kit change group, preserving unrelated work. Schema
or CLI compatibility changes require their documented migration path. Project
rollback is only designed here and belongs to each project's later adoption.
