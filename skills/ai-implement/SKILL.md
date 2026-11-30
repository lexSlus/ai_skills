---
name: ai-implement
description: Implement an agreed software change with scoped file ownership, regression tests and evidence, preserving existing work and leaving publication to a separate approved step.
---

# Implement the Agreed Change

Read [protocol](../ai-workflow/references/protocol.md), handoff, native guidance and
agreed plan/CI rows. Before edits meet implementation readiness; confirm worktree,
branch/snapshot/ownership/agreement and reconcile drift in the same plan.

- Reuse conventions/integration points; justify new abstractions. No unrelated
  cleanup, guessed defaults or hidden recovery.
- Add regression coverage where practical, including relevant failure, partial
  completion and repeat execution.
- Preserve others' edits; return collisions/new scope to the coordinator.
- Never change controls/checks/approvals for green. Legitimate control changes need
  agreed scope and independent review.
- Run `ai-verify`; disclose failures/missing dependencies. Simulation, skips and
  mocks are not production verification.

Return paths, fulfilled criteria, tests and limits. For corrections address confirmed
findings, explain disagreements, preserve repair count; stop writes before review.

No commit without user/task authorization; no push/PR/merge/deploy/production writes.
Use `ai-pr` for separately authorized publication.
