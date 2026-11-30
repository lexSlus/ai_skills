# One Task-Specific CI Plan

## Author Before Coding

Assign one plan ID/revision in the task record. Read native requirements, guidance,
workflows and referenced scripts/configs/manifests, via profile links or discovery.
Record source revision, dirty CI/config, base and scope including committed, staged,
unstaged and new files. Include team-mandatory checks and triggered jobs:

| ID / source at revision | Trigger / inputs | Local execution / coverage | Limits / evidence |
| --- | --- | --- | --- |
| Job/step or team rule + script/config | Event, branch/path filters, conditions, matrix/shards; actual paths/base | Exact command/cwd, runtime/tools/env/services; faithful CI mode and coverage versus task diff | Safety/approvals; differences, CI-only/unknown/N/A reason; result ref |

One row per materially different check/matrix entry. Explain OS/runtime, parallelism,
service and coverage differences, not just similar command names. No faithful local
equivalent: CI-only + reason. Undetermined command/requirement: unknown + resolving
actor. Absent/inaccessible CI: agree limited native checks, not invented CI coverage.

## Consume and Reconcile

Builders/verifiers reuse rows. Reviewers independently check sources, applicability,
execution and coverage, not just exits. `base...HEAD` tools may omit dirty/new files:
use supported explicit inputs or an agreed content-equivalent snapshot, else report
the gap. Never stage/commit or alter gates to manufacture coverage. The protocol
owns drift, result classifications, readiness and approvals. Update deltas only;
this plan is not a runner or guarantee of CI success.
