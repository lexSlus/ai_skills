# Role Selection

Model settings live in the TOML profiles, not repeated across skill procedures.
The default profile choices are recommendations, not benchmark guarantees.

| Work | Role | Model |
| --- | --- | --- |
| Coordination, architecture, final readiness | Primary session | GPT-6 Astra |
| Bounded evidence gathering | ai-researcher | GPT-6.1 Sol |
| Ordinary implementation | ai-builder | GPT-6.1 Sol |
| High-risk implementation | ai-critical-builder, instead of ai-builder | GPT-6 Astra |
| Independent code/contract review | ai-reviewer | GPT-6 Astra |
| UI behavior, accessibility and visual checks | ai-ui-reviewer | GPT-6.1 Sol |
| Security-focused review | ai-security-reviewer | GPT-6 Astra |

Ordinary work uses three contexts: primary, builder and separate reviewer. The
builder can investigate before coding. A research agent is optional, not a toll
booth for every task. UI behavior and visual review share one role initially.

Choose the critical builder before editing when the task changes persisted data
semantics, public contracts with significant compatibility risk, authorization,
payments, concurrency, deployment behavior or a difficult cross-service invariant.
Also escalate when evidence shows the ordinary builder's plan is unsound. Stop
the previous writer and pass the current state before switching; no dual ownership.

Use a security reviewer for changed trust boundaries, credentials, permissions,
unsafe parsing or externally controlled data reaching privileged operations. Use
the UI reviewer for user-visible behavior; a missing browser is reported as an
unverified criterion rather than guessed from source code.

Sol profiles use high effort; Astra profiles use high effort for consequential
implementation/review. The primary starts at medium effort. Extra-high is an
explicit escalation, not a universal default. Model availability and settings must
be confirmed in the actual client. Unsupported choices stop role launch; no silent
model substitution. The optional config caps active subagent threads at two.
