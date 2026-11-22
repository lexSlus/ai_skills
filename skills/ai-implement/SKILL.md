---
name: ai-implement
description: Implement an agreed software change with scoped file ownership, regression tests and evidence, preserving existing work and leaving publication to a separate approved step.
---

# Implement the Agreed Change

Read the shared [protocol](../ai-workflow/references/protocol.md), handoff packet,
applicable project guidance and the approved plan. Verify the working directory,
branch, starting snapshot and owned paths before editing.

- Reuse existing code conventions and integration points. Explain necessary new
  abstractions. Do not bundle unrelated cleanup, guessed defaults or hidden error
  recovery into the requested fix.
- Add a regression test for the reported failure where practical. Cover failures,
  partial completion and repeat execution when those are relevant to the change.
- Preserve another person's edits. A collision or new scope requirement goes back
  to the coordinator instead of being silently resolved by overwriting work.
- Do not edit workflow controls, check definitions or approval records to make the
  change pass. If the task legitimately changes them, get that scope agreed and
  have the resulting controls independently reviewed.
- Run `ai-verify`. Report failures and missing dependencies faithfully. Never
  claim a simulated, skipped or mocked operation was verified in production.

Return changed paths, fulfilled criteria, test evidence and remaining issues.
For review corrections, address confirmed findings, explain disagreements and
preserve the repair-cycle count. Stop writing before review begins.

Do not commit unless authorized by the user/task policy. Do not push, create a
PR, merge, deploy or modify production data. Use `ai-pr` for the separately
authorized publication phase.
