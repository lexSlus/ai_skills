---
name: ai-review
description: Independently review an implemented software change for concrete correctness, compatibility, test, security or UI problems using the user requirements and exact diff.
---

# Independently Review

Use the shared [protocol](../ai-workflow/references/protocol.md). The reviewer is
a different agent context from the writer. If that is impossible, label the work
self-review and report the missing independent check.

Read the original objective, agreed plan, applicable project guidance, base and
current snapshots, complete diff including uncommitted/untracked task files,
related consumers and verification evidence. Do not infer correctness from the
builder's summary. Stop if files are still being edited or evidence is stale.

For code/contract review, trace changed behavior, error propagation, boundary
cases, compatibility, concurrency and tests as applicable. Look for duplicated
logic, unnecessary abstractions and hidden fallbacks only where they create a
specific problem. Legitimate changes to existing tests are allowed; weakening
their assertions to hide regressions is not.

For a security lens, inspect changed trust boundaries, input-to-command/query/path
flows, secret exposure, access checks and new dependency/install behavior. Do not
perform destructive probes or use production credentials.

For a UI lens, inspect the approved test app at desktop/mobile sizes and exercise
loading, empty, failure, recovery and keyboard flows as relevant. Preserve the
established design system. A missing browser/environment is a limitation, not a
successful visual review. Stop only processes you started and tracked by identity.

Do not edit application files or re-run broad suites unnecessarily. Run a narrow
safe check to confirm a suspected defect when useful. Return:

- Snapshot and scope examined; actual role/model and check evidence consulted.
- Blocking findings ordered by severity, each with location, failure scenario,
  impact and evidence. Mark uncertain hypotheses as uncertain.
- Non-blocking observations and pre-existing unrelated issues separately.
- Missing verification and a readiness recommendation, never publication approval.

If no findings are discovered, say so and state remaining limitations. After
corrections, verify the fixes and their wider impact on the new snapshot, not just
whether the old offending line disappeared. Return findings to the coordinator.
