# Agent Memory Kit Eval Suite

Version: v5.0.0

This folder contains a portable starter eval-suite for Agent Memory Kit.

The suite checks contract behavior, not general model quality.

Primary categories:

- action intent;
- grounding;
- retrieval;
- memory compiler;
- external research boundary;
- long-task continuity;
- side-effect safety;
- owner-control workflow;
- implementation minimalism;
- significant-work handling;
- eval automation triggers;
- new-project adoption;
- usage/adoption behavior.

Recommended flow:

1. Read `eval_manifest.yaml`.
2. Read `eval_trigger_policy.yaml` to decide whether smoke, category, or full eval should run.
3. Run cases from `core_behavior_eval_cases.yaml`.
4. Grade with `grader_rubric.yaml`.
5. Store run notes using `eval_run_report_template.yaml`.
6. For any failure, capture a trace using `eval_trace_template.yaml`.
7. Convert repeated or critical failures using `failure_to_eval_case_template.yaml`.

This suite can be run manually, checklist-assisted with `tools/run_eval_checklist.py`, or later automated by a full harness.

## Optional managed-file update check

When adapting a project installer, compare the incoming and installed file bytes
with the SHA-256 recorded after the last successful installation. This check is
for an existing managed file. First installation and deletion follow the
project's own lifecycle rules.

| Observation | State reported before writing |
|---|---|
| Previous digest missing | `unknown_origin` |
| Both match the previous digest | `unchanged` |
| Both match each other after changing | `converged` |
| Only the supplier changed | `upstream_only` |
| Only the installed copy changed | `local_only` |
| Both changed to different bytes | `conflict` |

Run `python managed_update.py INSTALLED INCOMING --previous-sha256 HASH` from
this folder for a read-only reference result. Omit the digest to check an old
installation without a receipt. A project preview should show the path and its
planned action under that project's update, preservation and backup policies.
Persist the new installation digest only after the corresponding write succeeds.

Run `python test_managed_update.py` for temporary-file scenarios. The test
installs initial bytes, independently changes each side and repeats preview.
It also exercises a sample overwrite-with-backup policy and verifies the next
preview against the newly installed bytes. Run the same scenarios against the
project's installer to validate its actual write policy.

The previous-installation fingerprint technique comes from
[Agent Memory Kit main, portable installer](https://github.com/Vellforzi/AI-assisted_System_Design_and_Agent_Memory_Kit/blob/7d66f425b5f15831e684901e054bcefff626064d/Agent%20Kit/portable/manage.py).
