# Design and Reference Review

Research date: 2026-11-22. This is an original, smaller Codex implementation of
the user's approved requirements, not a port or copied prompt bundle. The external
reference was read as design evidence, not executed. Source URLs below track its
main branch and may change.

## Each Reference Role and Our Decision

| Reference component | Observed responsibility | Our design choice |
| --- | --- | --- |
| [Factory skill](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/skills/factory/SKILL.md) | Coordinates issue jobs and stage agents | ai-workflow coordinates a local user task; issue queue is not required |
| [Intake](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/agents/intake.md) | Scope/risk admission | ai-research gathers facts; coordinator keeps user control over scope |
| [Spec writer](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/agents/spec-writer.md) | Acceptance specification | ai-plan in the Astra primary session; unresolved decisions stay visible |
| [Builder](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/agents/builder.md) | Implementation and publication | ai-implement stops at local evidence; ai-pr is a separate consent step |
| [Code review](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/agents/reviewer-code.md) | Correctness/style/tests | Separate Astra context checks requirements and precise source state |
| [Security review](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/agents/reviewer-security.md) | Security-specific findings | Conditional Astra lens; evidence required, no security certification |
| [UX review](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/agents/reviewer-ux.md) | User flows and accessibility | Sol UI role with actual browser evidence when available |
| [UI review](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/agents/reviewer-ui.md) | Visual consistency | Combined with UX to avoid an extra mandatory agent |
| [Approver](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/.claude/agents/approver.md) | Merge or escalate | Astra reports readiness; the human decides publication, merge is out of scope |

## Runtime and Script Decisions

The reference uses [configuration](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/factory/config.json),
[routing](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/factory/bin/route),
[a check gate](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/factory/bin/gate)
and [a state script](https://github.com/zazencodes/zazencodes-season-3/blob/main/src/software-factory-claude-code-v2/factory/bin/job).
The state script has remote write and cleanup responsibilities, not merely status
reporting. We do not import this behavior. Unknown remote outcomes require read-back
before retry; changing a base or source invalidates affected review evidence.

Our version delegates with native Codex, stores a compact task record when useful,
and reuses the project's own check commands. It includes no scheduler, queue daemon,
custom state-machine service, price estimator, browser dependency, auto merge or
automatic worktree cleanup. These are deliberate scope boundaries, not promised
features. We add only an installer and read-only snapshot helper where deterministic
behavior has immediate value.

The reference's GPLv3 text and commercial offer were inspected. None of its scripts,
agent prompts, dashboards, fixtures or installation code are included here. This is
not a security audit of that repository or a legal determination about derivative
works. Publication licensing for this bundle remains the owner's decision.

## Codex Mapping

[Custom agent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents)
defines per-agent TOML and model settings. We use named project profiles and keep
permissions with the host. The primary is configured separately; a custom agent
profile does not change the model of an already running main chat.

[Skills documentation](https://learn.chatgpt.com/docs/build-skills) defines the
SKILL.md format and project discovery. The installer targets `.agents/skills/`
and `.codex/agents/` without replacing existing guidance/configuration. There is
no automatic runtime discovery or model availability guarantee from static parsing.

## Verification Boundaries

Automated tests cover the bundle structure, managed installation/update conflicts,
path safety and source fingerprint behavior. [Runtime scenarios](acceptance.md)
cover the additional agent/client behavior that requires a real pilot. Independent
review findings are resolved before publication, but no static test proves an agent
will always obey instructions. See [security](security.md) for actual boundaries.
