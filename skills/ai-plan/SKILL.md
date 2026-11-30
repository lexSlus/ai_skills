---
name: ai-plan
description: Turn researched software requirements into a bounded implementation plan with acceptance criteria, compatibility analysis and a verification strategy before code changes.
---

# Define the Change

Use the shared [protocol](../ai-workflow/references/protocol.md) and
[routing rules](../ai-workflow/references/routing.md). Planning belongs to the
Astra coordinator. Do not replace missing facts with confident architecture.

Produce a short plan containing:

1. Current behavior and the required observable change.
2. In-scope areas, non-goals and existing patterns to reuse.
3. Acceptance criteria and a concrete check for each.
4. Data/API compatibility, error behavior, retries and partial results where relevant.
5. Implementation steps and the chosen writer/review roles.
6. One source-derived [CI plan](../ai-workflow/references/ci-plan.md), reused by
   later stages (triggers/inputs, faithful local coverage, CI-only/unknown limits).
7. Risks, reversibility and decisions requiring the user.

Use project-native tooling; no new framework, dependency, fallback or abstraction
without a demonstrated need. A migration or deploy plan is not permission to run
it. Explain when the safe minimum does not satisfy the full request.

For a material/high-risk change, present the plan and wait for agreement. Do not
re-ask approval for an unchanged plan already explicitly approved. If research
changes the agreed scope, stop and return the revised decision to the user.
