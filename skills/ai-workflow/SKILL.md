---
name: ai-workflow
description: Coordinate a scoped software change through research, planning, implementation, verification and independent Codex subagent review. Use for end-to-end development work or an explicit workflow request, not a simple factual question.
---

# Coordinate Development

Read [protocol](references/protocol.md) and [routing](references/routing.md).
The primary coordinates; confirm its actual model, asking the user to select Astra
if needed. Instructions cannot change models. Launch only relevant roles.

1. Establish task/repository/Git/native guidance; verify the manually owned profile
   against sources. No issue/GitHub connection required.
2. Confirm installed skills/models/delegation tools. Real implementation/review
   delegation is required; if unavailable, disclose and ask about single-agent
   work. Never label self-review independent.
3. Use `ai-research` and `ai-plan` for the single CI plan before code. Delegate
   research only if useful; otherwise the worker researches. Surface rejection/rescope.
4. Meet protocol implementation readiness; wait for material/high-risk plan agreement,
   without re-asking for unchanged approved scope.
5. Give one selected builder `ai-implement`, explicit ownership and the handoff,
   not conversation history.
6. Run `ai-verify`; return failures with evidence to that writer, not a false pass
   for missing checks/environment.
7. Freeze writes; run separate Astra `ai-review`, with UI/security only if applicable.
   Await required reviews, validate findings, then repair and rerun affected checks.
8. After two repair cycles, escalate unresolved/disputed findings with evidence/options.
   New workers do not reset the counter.
9. Report protocol stage/snapshot/evidence/risks; use `ai-pr` only if requested or ask.

Keep the [task record](references/task-record.md) in session or approved local
storage, sufficient to resume without credentials/private raw logs. Capture useful
results and close completed helpers.

Completion permits no push/PR/comment/merge/release/deploy/production mutation.
Changed diff, destination or discovered external side effects invalidate affected
publication approval.
