# GIS harness integration plan

Status: proposed; implementation not started
Last aligned: 2026-09-07
Audience: owner and a fresh GIS external-memory implementation context
Runtime impact: none from this plan; customer adapter activation is separate
Authority: owner-requested planning artifact, not permission to modify GIS

## Outcome and completion boundary

Selectively adopt the Kit harness improvements into GIS external agent guidance:
scoped local autonomy, bounded retrieval, task continuity after compaction,
steering, proportional verification, and explicit context budgets. Preserve
the current Standard profile, specialized maps, external/customer separation,
and critical test-evidence requirements.

The executable goal covers external-memory engineering and a verified transfer
package. It does not activate or modify the customer-workspace adapter.
Report these separately: external-memory engineering, adapter activation,
empirical model validation, and publication. A prepared package is not active
customer adoption. The [companion goal](gis_harness_integration_goal.md) is ready
for explicit owner submission; it has not been dispatched by this planning task.

## Repositories and source identity

| Role | Location and base |
|---|---|
| New Kit source | C:/Alex/Self/projects/AI-assisted_System_Design_and_Agent_Memory_Kit-harness; uncommitted detached worktree from new_version at 6e6ccbde76d329cfc275ee33bacb7e428cc02be3 |
| GIS external memory target | C:/Alex/Self/projects/workspace-memory-gis; configured branch main; observed HEAD 1a9e3f5195402e2f66944bc90b8cc5e68a7c3495 |
| Project manifest | projects/gis2-front/project.json within external memory |
| Agent entrypoint | projects/gis2-front/agent/AGENTS.md |
| External workspace | projects/gis2-front/workspace |
| Customer source / local adapter | C:/Alex/Magnus/projects/gis2.0-front; product base dev; no writes in this goal |

The base commit alone does not contain the improvements. Verify the actual
[source file hashes](gis_harness_source_snapshot.json) before borrowing content.
If they differ, inspect the relevant delta and record the accepted updated
fingerprint; do not silently fall back to Kit main or reset newer work.
If the worktree is unavailable, obtain the actual patch/files before claiming
integration. Do not require a Kit commit or publish merely to adopt locally.

The earlier diagnostic read set is AGENTS, .codex/navigation.md, NEXT_STEPS and
current_status: 83,654 bytes / 20,915 estimated tokens. AGENTS alone is 13,159
bytes. These are dated size observations, not measured model input or savings.
Recompute them from the actual target before implementation.

## Reinspection findings that change the rollout

1. The canonical agent tree and workspace copies are regular files and differ.
   Their navigation files are 8,217 and 8,608 bytes respectively. The workspace
   AGENTS adds external-memory and repository-boundary guidance. Establish which
   copy supplies each transfer path; blind mirroring would lose valid rules.
2. project.json records Kit main / 21e7e0a7c2001cf150ef45c65a5a6be003081924,
   while workspace/.codex/agent-kit/manifest.json records new_version /
   8fb02b9ced6888ba56c5cb0adaa7ac2a988772bd. Preserve them as observed provenance;
   neither identifies the new uncommitted harness patch.
3. The installer honors --preserve-config only for group "config", but the
   bootstrap is group "local-config". That flag alone does not protect it.
4. The full transfer manifest includes weekly-audit scripts, operational docs,
   local src README files and obsolete-file removal. It is too broad for this
   harness-only change. A selective package and verified path list are needed.
5. Installer dry-run skips writes and post-install checks in the inspected code.
   A successful dry-run therefore proves neither checks passed nor activation.

These are planning observations, not a repair of the installer or project state.

## Scope and invariants

Permitted in the future submitted goal: affected external-memory instructions,
navigation, named governance policies, their compatible mirrors, focused
checks, optional budget policy/helper adoption, provenance and review artifacts,
and a selective transfer package tested against a temporary fixture.

Keep customer requirements/task status authoritative; no invented internal
backlog, task priorities or acceptance. Retain FSD boundaries, public APIs,
generated-code restrictions, existing workspace identity and all customer
write restrictions. Project Map stays secondary; working_state stays
emergency-only and must not be populated just to document this integration.

No customer files, product code, src documentation, package files, dependencies,
global Codex settings, audit operations/runs/baselines, weekly-audit runtime,
schedulers, external task systems, secrets or account state may change.
Do not start a product audit or refresh customer dev for this documentation task.
No commit, push, deployment, publication, integration installation or merge commit.

## G1 — Freeze inputs and resolve copy ownership

Read applicable instructions, bootstrap, project manifest, workspace navigation
and only relevant transfer/check scripts. Inspect branch/HEAD, all changes,
links/junctions and the relationship of canonical/adapter paths. Ensure an
external-memory write will not write through a link into the customer tree.
The current source-authority and runtime boundary remain binding.

Honor the established external-memory pre-write sync: the submitted goal may
allow fetch and fast-forward-only of its configured main when clean. Do not
reset/diverge/merge-commit or touch the customer repository. Use an isolated
worktree from the verified memory main if the canonical checkout is occupied.
Record any resulting difference between engineering preparation and activation.

Record source hashes, target hashes, branch/HEAD and a restore copy of intended
targets outside source directories. Build a bounded ownership/difference table
for agent/AGENTS.md versus workspace/AGENTS.md and agent/codex/** versus
workspace/.codex/**. Preserve intentional differences; do not make all files
equal just to clear drift checks.

Acceptance: every intended writable path has an owner, source, resolved target,
scope and rollback copy; no ignored customer path is implicitly writable.

## G2 — Align action, authority and continuity

Modify the appropriate copies of:

- projects/gis2-front/agent/AGENTS.md and workspace/AGENTS.md;
- agent/codex/source-authority.md and workspace/.codex/source-authority.md,
  only where authority/retrieval wording needs alignment;
- agent/codex/project-map/permissions_policy.yaml and retrieval_policy.yaml,
  and the corresponding workspace/.codex/project-map policies.

Adapt the contract to the existing small GIS YAML dialect; do not replace it
with the entire Kit permission template or duplicate the full Kit in AGENTS.
A clear fix/build/change request includes necessary local work and checks in
its scope, without magic mode words or repeated approval. Review/plan/answer
permit relevant inspection, not implementation. Preserve actual host/domain
constraints and report material conflicts using the exact source and rule.

Compaction preserves the active objective, authorization and completed steps.
Transient continuity, optional checkpoints and accepted durable memory remain
distinct. Verify only the next action's evidence/receipts; uncertain receipt
status blocks dependent retries. Corrections steer the active task; status
questions do not cancel it; explicit cancellation does.

This goal explicitly scopes named governance-policy edits. It does not grant
automatic Project Map updates during later ordinary work or authorize changing
working_state merely because this integration completed.

Acceptance: no contradictory active mirror requires a new apply request or
checkpoint solely because compaction happened; all domain gates remain intact.

## G3 — Narrow continuation context without losing constraints

Align both navigation copies, workspace/docs/NEXT_STEPS.md and
workspace/docs/context_packs/current_status.md. Use NEXT_STEPS as a compact
current-task pointer, blockers and requirement/spec links. Keep current_status
as deeper dated context when its contents are relevant; do not duplicate its
historical narrative in every startup.

Before moving any text, identify retained locations for every active boundary,
open commitment and continuation-critical fact. Move genuine history into an
explicitly historical document only if needed, preserving attribution and links.
Do not infer customer task completion from a narrative. Keep specialized maps
selective; no whole-map or whole-repository startup.

Declare profile read sets for:
- a targeted question/review: instructions, authority constraints, navigation,
  and only the relevant evidence;
- continuation: the compact current-task pointer plus affected evidence;
- recovery: transient state and next-action evidence; emergency working_state
  only when it is actually relevant.

Proposed initial acceptance limits for the named continuation set:
16,000 estimated tokens and at most eight sources; independently 12,000
always-loaded tokens, six always-loaded sources, and 48,000 absolute tokens.
Use 32,768 automatic-chain bytes only as a conservative example until effective
host limits are known. Count every applicable instruction, not only root AGENTS.
An 8 KiB root instruction file is an editorial target, not a reason to remove
rules. A necessary budget change needs a documented reason and preserved scope.

Adopt workspace/docs/context_budget_policy.yaml and the existing Kit helper
only if a maintained check is useful. Otherwise run the helper directly from
the fingerprinted Kit source; do not create a second budget implementation.
Required-source coverage must be strict; size-only success proves no readiness.
Unknown global/host instructions make chain coverage partial, not verified.

Acceptance: measured before/after bytes and estimator totals; complete declared
coverage within adopted limits; required authority and task constraints retained.
No model token or cost reduction claim follows from these measurements.

## G4 — Prepare a safe, selective transfer

Relevant surfaces: agent/codex/agent-kit/manifest.json,
workspace/.codex/agent-kit/manifest.json, and the associated export/install
scripts and installation notes in both trees.

Preserve prior provenance and record the new selective overlay separately with
source branch/base, working-tree identity and exact file hashes. Do not claim
the entire project was rebased to a Kit version or rewrite historical commit
fields as if an uncommitted patch had a commit. Resolve provenance discrepancies
with evidence; if their history is uncertain, record that uncertainty explicitly.

Construct a reviewed package containing only the necessary harness paths.
Exclude bootstrap/local config, audit runtime, src/**, package/dependency files,
operations state, and every unrelated managed entry. Do not run the full
installer against the real customer root under this goal.

If existing tooling is used, fix its config-preservation mismatch or make the
selective package explicitly omit all local-config paths. Prefer the smallest
maintained solution, retaining full-install compatibility. Any helper change
requires focused regression tests. Never rely on --preserve-config alone.

Test dry-run and actual install against a temporary simulated adapter:
preserve a sentinel bootstrap/local-config byte-for-byte, preserve unrelated
files and obsolete sentinels, change only the approved paths, verify backups,
then repeat install to demonstrate no additional changes. Keep obsolete removal
disabled for this package. Assert the reported changes equal the reviewed set.
No commands may start audits, fetch customer code or write product state.

Acceptance: reviewed package, file hashes, exact dry-run diff and successful
scratch installation/rollback evidence. customer_adapter_activation remains
not_applied. If an existing live link means external changes would activate
immediately, prepare in an isolated memory worktree and report activation pending.

## G5 — Validate governance and observed behavior

Inspect checks before executing them; run in the correct external workspace.
Existing commands include:

    powershell -NoProfile -File .codex/scripts/check-agent-smoke.ps1
    powershell -NoProfile -File .codex/scripts/check-agent-drift.ps1
    node scripts/docs-governance.mjs AGENTS.md docs/NEXT_STEPS.md docs/context_packs/current_status.md

Use supported actual document paths. Drift checks may read package/src from
the declared customerWorkspace; permit only bounded read-only access required
by a check, never customer update or product mutation. Separate pre-existing
failures from regressions. Adapt stale prose assertions to the new contract,
but retain independent expected outcomes and forbidden counterexamples.

Add or adapt cases in the canonical and mirrored manual smoke-case surfaces:
analysis without edits; authorized local fix without duplicate approval;
continuation without mandatory checkpoint; stale map versus current source;
compaction with a valid completed-action receipt; correction/status/cancellation;
external-memory versus customer scope; focused versus critical verification;
local-config preservation and selective-install idempotence.

Documentation-only changes need governance/link/budget checks, not npm run fix
or the full product suite. Product work remains a separate task and retains the
current verify:full gate. Critical/shared behavior retains contract-first tests,
causal red-green evidence, independent challenge and required UI/backend,
TypeScript and Storybook evidence. Do not weaken these gates as part of
context reduction.

Distinguish structural tests, authored traces and actual model runs. The source
Kit report records one Sol diagnostic and an Astra rejection by CLI 0.146.0;
it does not establish GIS model readiness. Recheck a suitable existing eval
surface only if needed; do not upgrade the client or add paid infrastructure.
Record model comparison not_run if the prescribed comparison cannot run.

Acceptance: applicable structural checks pass, material regressions are fixed,
and unexecuted behavioral/model claims remain explicit.

## G6 — Deliver review and activation handoff

Produce a concise adoption report in the selected external-memory worktree:
changed paths and hashes, source overlay provenance, rule-preservation mapping,
before/after budgets, check receipts, transfer/rollback evidence and limitations.
Use existing documentation placement rules and link the report from appropriate
navigation without introducing another status registry or internal backlog.

Definition of done:
- G1–G5 engineering outputs are present and reviewable;
- named governance and navigation copies agree on behavior while retaining
  intentional adapter differences;
- no active constraint disappeared to meet a size target;
- applicable checks pass or a documented pre-existing/environmental limitation
  is clearly separated from a new defect;
- the selective package and rollback were verified in scratch space;
- no customer/product/operations or unscoped memory changes occurred.

Report external_memory_engineering: ready_for_review,
customer_adapter_activation: not_applied, publication: not_performed, and the
actual model-evaluation status. Full customer adoption requires a separate
owner instruction permitting the exact ignored adapter paths. Present that
path list and rollback evidence so the later approval is concrete.

Rollback restores only this task's backed-up external-memory targets and
overlay/manifest entries, preserving newer independent work. Never use a
repository-wide reset or replay old project status over current state.
