---
name: ai-review
description: Independently review a materially risky plan before code or an implemented change against original criteria, consumers and evidence. Plan review and later diff review are distinct.
---

# Independently Review

Use [protocol](../ai-workflow/references/protocol.md) in a separate context from
the writer; otherwise disclose self-review and the missing independent check.

For requested/triggered plan mode, read [plan review](references/plan-review.md).
Otherwise use diff mode below.

## Diff Mode

Read original objective, plan, native guidance, base/current snapshots, complete
diff including dirty/new task files, consumers and evidence. Independently reconcile
CI rows with native rules/CI, inputs and coverage/limits, not builder summaries.
Stop on concurrent edits or stale evidence.

Trace behavior/errors/boundaries/compatibility/concurrency/tests. Flag duplication,
abstractions or hidden fallbacks only for specific problems. Legitimate test changes
are allowed, weakened assertions hiding regressions are not.

Security: inspect trust boundaries, input-to-command/query/path flows, secrets,
access checks and dependency/install behavior; no destructive probes/production credentials.

UI: use the approved test app at desktop/mobile sizes; check relevant loading/empty/
failure/recovery/keyboard flows and preserve its design system. Missing browser/env
is a gap, not a pass. Stop only processes you started and tracked by identity.

No edits or unnecessary broad reruns; use narrow safe checks for suspected defects.
Return:

- Snapshot/scope, actual role/model, consulted evidence.
- Blockers by severity with location/scenario/impact/evidence; label uncertainty.
- Non-blocking and unrelated pre-existing issues separately.
- Verification gaps and readiness recommendation, not publication approval.

Report no findings explicitly with limits. After corrections check fixes and wider
impact on the new snapshot, not just removed lines. Return findings to coordinator.
