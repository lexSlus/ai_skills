---
name: ai-workflow
description: Coordinate a scoped software change through research, planning, implementation, verification and independent Codex subagent review. Use for end-to-end development work or an explicit workflow request, not a simple factual question.
---

# Coordinate Development

Read [the protocol](references/protocol.md). Use [routing](references/routing.md)
to select roles; do not spawn every role by default. The primary session is the
coordinator, not another worker. Confirm its model rather than claiming to change
it with instructions. Ask the user to select Astra when necessary.

1. Establish the authorized task, repository, working tree state and applicable
   project guidance. Local tasks do not require an issue or GitHub connection.
2. Check that the installed `ai-*` skills, selected models and subagent tools are
   available. This workflow requests real delegation for implementation/review.
   If unavailable, describe the limitation and ask whether to continue as a
   single-agent task; never present a self-review as independent review.
3. Use `ai-research` and `ai-plan`. Delegate a separate research question only when
   it helps; otherwise the worker researches before editing. Do not let an intake
   agent reject or rescope the user's request without surfacing that decision.
4. For a material or high-risk plan, wait for user agreement before implementation.
   An already approved plan need not be approved again unless its scope changes.
5. Assign one writer with explicit ownership. Use the selected builder profile and
   `ai-implement`; give it the handoff packet, not the full conversation history.
6. Run `ai-verify`. Failed checks return to the same writer with actual evidence.
   Missing checks or an unavailable environment are not successful verification.
7. Stop writes and start the separate Astra reviewer with `ai-review`. Add UI or
   security review only if applicable. Wait for all required reviews. Validate
   findings before asking the writer to fix them. Re-run checks after edits.
8. After at most two repair cycles, unresolved or disputed findings go to the user
   with evidence and options. Do not reset the counter by spawning new workers.
9. Report fulfilled acceptance criteria, test results, review findings and residual
   risk. Use `ai-pr` only if publication is requested or offer it as a question.

Keep a compact task record using [the template](references/task-record.md), either
in the session or in a user-approved local artifact location. Save enough to
resume; never put credentials or raw private logs into it. A completed agent
thread is closed once its useful results have been captured.

No push, PR, remote comment, merge, release, deployment or production mutation is
implied by completing this workflow. A prior publication approval does not cover
a changed diff, destination or newly discovered external side effect.
