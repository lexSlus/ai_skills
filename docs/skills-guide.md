# Skills, Models and Handoffs

A skill is reusable task guidance. An agent is a separate execution context.
An MCP connection supplies tools or external data; it does not create this flow.
Installing seven skills does not launch seven agents.

## 1. ai-workflow: Coordination

Owner: Astra in the primary session. Input: the user's objective and the actual
project. Establish scope, discover existing guidance, assign one writer and
request only relevant independent reviews. Keep the task's repair budget across
handoffs. Output: an evidence-backed result, unresolved decisions and an optional
publication question. Do not manufacture independent agents when delegation is
unavailable. A state note is not an approval or proof of completion.

## 2. ai-research: Evidence

Owner: optional Sol researcher, or the current agent for a narrow question.
Input: a bounded uncertainty, relevant paths and allowed data sources. Trace
current behavior and consumers, consult primary documentation when needed and
distinguish observations from hypotheses. Output: references, compatibility risks
and unanswered questions. No application edits, external comments or broad
collection of unrelated private context. Research does not choose the user's
scope or promise that an untested change works.

## 3. ai-plan: Agreement

Owner: Astra coordinator. Input: requirements and researched evidence. Specify
observable acceptance criteria, non-goals, compatibility, writer ownership and
one source-derived CI plan. Output: a plan and decisions needing user agreement. A
material scope change returns here. A small task need not acquire a long design
document; a risky contract change cannot skip consumer analysis.
Resolve behavior-changing ambiguity from evidence or concrete owner alternatives.
Material risk triggers existing `ai-review` plan mode before affected code, bound
to the exact plan revision; this is not owner agreement or later diff review.

## 4. ai-implement: One Writer

Owner: Sol normally; Astra replaces Sol for high-risk changes. Input: agreed plan,
worktree/base, owned paths, constraints and checks. Write the smallest complete
solution and regression tests, preserving unrelated edits. Output: actual diff,
commands/results and limitations. Findings return to this same writer. Tests may
change for legitimate requirements, never merely to hide failures. No publishing.

## 5. ai-verify: Real Checks

Owner: writer or coordinator using actual commands, not another mandatory LLM.
Input: the same CI plan and exact source state. Inspect commands for side effects,
run project-native tests/builds and capture exit codes. The snapshot helper binds
evidence to tracked and unignored files, not to a claim in an agent's message.
Output: passed, failed, unavailable and inapplicable checks separately. It is not
a universal CI runner or security sandbox. Optional release mode prepares checks
during review and, after confirmed deployment and separate live authorization,
binds read-only evidence to actual serving versions/config and bounded scope.
Local/CI passes never substitute for that evidence.

## 6. ai-review: Independent Assessment

Owner: a separate Astra reviewer. Sol handles optional UI/UX review; a separate
Astra security role is added when the risk merits it. Input: original acceptance,
actual diff/snapshot and evidence, not just the builder's summary. Output:
prioritized, substantiated findings and remaining test gaps. Reviewers do not edit
the implementation. Freeze writes during review; source changes invalidate
affected findings. Missing browser access cannot become a passed visual check.
Plan mode instead receives the exact plan revision, original criteria and consumer
evidence, and tests risky decisions against counterexamples/checks before code.
Both modes use the existing reviewer; neither approves publication or live access.

## 7. ai-pr: Human Publication Decision

Owner: coordinator after readiness assessment. Input: exact diff, destination,
account, branch/base and relevant CI effects. Propose commit/push/draft PR and ask
for explicit approval unless those exact actions are already authorized. Output:
either a proposal with no external writes, or a verified draft PR URL and CI
status after approved actions. Never merge, deploy or blindly retry a timed-out
write. Existing user edits do not become part of a commit by convenience.

## Typical Agent Counts

- Small bug: primary Astra, one Sol builder, then one separate Astra reviewer.
- Risky change: primary Astra, independent plan review, one Astra builder, then
  independent diff review; the existing reviewer role serves both review modes.
- UI change: add a Sol UI reviewer alongside code review when a browser is usable.
- Security-sensitive work: add Astra security review; queue roles if both helper
  slots are occupied. Completed helpers are closed when their results are captured.

At most two helpers are active at once, excluding the primary session. There is
only one application writer. There are not three competing builders or multiple
simultaneous task queues. Independent reviews can be parallel; edits and review
of the same snapshot cannot.

## Reuse in Another Project

Install the same bundle, then maintain the compact [project profile](../templates/project.md)
linking that repository's native rules, requirements, CI and safe checks. The
installer never owns this profile. Add domain skills separately
and reference them from project guidance. Do not bake a client's stack, cloud
account, scraper flow, credentials or repository names into these generic skills.
MCP access remains project/account-specific and is not installed by this bundle.

Use `$ai-workflow` for the full process, `$ai-research` for investigation only,
`$ai-review` for an independent review request and `$ai-pr` when you want to
discuss publication. Selecting a skill does not override the user's no-edit or
no-publish constraints. Model IDs and reasoning settings are explicit in the
profiles; unavailable models require a visible decision, not a hidden fallback.
