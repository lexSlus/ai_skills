# Conditional Plan Review

Read only when the protocol's material-risk trigger applies or a plan review is
explicitly requested. An ordinary fix with understood behavior and bounded impact
continues through the normal implementation/diff-review route.

Use the existing independent reviewer, in a fresh context separate from the plan
author and writer. Supply original criteria, exact plan ID/revision (immutable ref
or content fingerprint), relevant source/consumer/config evidence, CI-plan rows,
resolved owner decisions and remaining uncertainties. Do not send only a persuasive
author summary. Freeze the reviewed plan and relevant inputs while reviewing.

For each materially risky decision, connect:

- The original criterion/invariant and affected consumer.
- The exact proposed step/contract, including failure, recovery, partial completion
  and retry/idempotency behavior where relevant.
- A concrete counterexample that could violate it (not a style preference).
- A discriminating check or evidence showing whether the plan handles that case.

Return plan revision and evidence refs, findings/uncertainties, required checks and
whether blocking issues remain. Missing consumer evidence or unresolved behavioral
ambiguity blocks affected implementation; ask the owner with alternatives, not a
guessed default. Do not edit code, execute a migration or probe production.

The coordinator records this result in the existing task record. Before writing,
confirm that agreement, source assumptions, plan revision and review still match.
Changes to behavior, contracts, risk, consumers or checks invalidate affected plan
review; submit the revised plan before affected code. Explain any retained evidence.
No automatic broad re-review loop for editorial changes or ordinary fixes.

This pre-code assessment cannot be satisfied retrospectively by diff review. Later
independent review must still inspect the actual implementation and test evidence.
Neither review constitutes user agreement, publication approval or live authority.
