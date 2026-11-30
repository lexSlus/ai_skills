# ai_skills

A portable, human-controlled development workflow for Codex. Astra plans and
reviews; Sol researches and implements ordinary changes. Project expertise stays
in the project, not in this repository.

This is an instruction and configuration bundle, not a daemon or an autonomous
GitHub bot. Installing it does not start agents, run project code, or publish work.

## Workflow

Request -> evidence -> scoped plan -> implementation -> checks -> independent
review -> report -> optional, explicitly approved draft PR.

```mermaid
flowchart TD
    request[User task] --> research[Evidence: Sol or coordinator]
    research --> plan[Scope and plan: Astra]
    plan --> agreement{Material change agreed?}
    agreement -->|No| human[Ask the user]
    agreement -->|Yes or already agreed| build[One writer: Sol or Astra for high risk]
    build --> checks[Real project checks]
    checks -->|Fail, within repair budget| build
    checks -->|Pass| review[Independent Astra review; optional UI/security]
    review -->|Confirmed issue, within repair budget| build
    review -->|No blocking findings| report[Evidence and remaining risks]
    report --> consent{Explicit publication approval?}
    consent -->|No| stop[Stop with local result]
    consent -->|Yes| pr[Authorized commit/push and draft PR]
```

- The main Astra session coordinates and makes the final readiness assessment.
- One Sol worker owns code changes. Use the Astra worker instead for high-risk work.
- A separate Astra reviewer checks the exact implementation against the request.
- Optional Sol research/UI and Astra security roles run only when justified.
- Default operating policy: one task, one writer, at most two active subagents,
  and two repair cycles before asking the user for a decision.
- No automatic push, PR, merge, deployment, or production data mutation.

Materially risky plans use the existing independent reviewer before code; ordinary
fixes do not add a gate. Optional release evidence is prepared during review and
run only after deployment with separate live scope/budget approval. Demonstrated
recurrence adds the smallest project-local prevention, not more roles or loops.

See [the protocol](skills/ai-workflow/references/protocol.md),
[role selection](skills/ai-workflow/references/routing.md), and
[security boundaries](docs/security.md).
The [skill-by-skill guide](docs/skills-guide.md) explains inputs, outputs, model
ownership and handoffs without requiring knowledge of the reference repository.

## Install Into a Project

Requires Python 3.11+ and a Codex client supporting custom agents. No Python
packages are required. Clone this repository into a separate directory, inspect
it, and check out a commit you trust before installation.

```bash
git clone https://github.com/lexSlus/ai_skills.git
cd ai_skills
python3 -m unittest discover -s tests -v
python3 scripts/validate.py
python3 scripts/install.py --project /absolute/path/to/project
python3 scripts/install.py --project /absolute/path/to/project --apply
```

The first install command is a dry run. The second writes only this bundle's
namespaced skills, agent profiles and installation manifest. It does not change
your Codex model, permissions, MCP connections, AGENTS.md, Git settings or CI.
It makes no network requests and executes no project commands.

1. Fill the compact, manually owned [project profile](templates/project.md) in
   existing guidance or `AI_WORKFLOW.md` linked from `AGENTS.md`. Link native
   requirements/rules, CI, safe checks and approvals; do not replace team rules.
2. Review [the optional Codex config](templates/codex-config.toml.example). Merge
   it manually only if appropriate. A runtime concurrency cap requires this
   configuration; a sentence in a skill is not an enforcement mechanism.
3. Select `gpt-6-astra` for the main session. Agent profiles select their own
   models. Check account/client availability before starting work.
4. Start a fresh Codex session in the project and invoke `$ai-workflow`, for example:
   `Use $ai-workflow to fix this bug. Use the configured subagents. No publishing.`
5. Confirm the skill and named roles are actually available. Missing models or
   subagent tools are reported, never silently replaced or simulated.

Skills can be selected automatically when their descriptions match, or invoked
explicitly. A matching skill never constitutes approval for external actions.
Each task derives one [CI plan](skills/ai-workflow/references/ci-plan.md) before
coding and reuses it through review. Stage-relative readiness is snapshot-bound:
locally ready to propose a draft with hosted-only checks pending is not merge-ready
or permission to publish. Use a compact [cold handoff example](skills/ai-workflow/references/cold-handoff-example.md)
to resume without copying conversation history; fresh review still checks originals.

## Bundle Contents

| Skill | Purpose |
| --- | --- |
| `ai-workflow` | Coordinate the full workflow and handoffs |
| `ai-research` | Gather evidence without changing application code |
| `ai-plan` | Define scope, risk, acceptance and checks |
| `ai-implement` | Make the approved, bounded change |
| `ai-verify` | Run real checks and record exact snapshot evidence |
| `ai-review` | Independently assess correctness, security or UI |
| `ai-pr` | Prepare a publication proposal; act only after confirmation |

All seven install together because they share the protocol. Agent TOML files live
in `agents/`; installation places them in `.codex/agents/`. Skills go into
`.agents/skills/`. No global installation is performed.

## Updates and Removal

Review the new repository commit first, then run:

```bash
python3 scripts/install.py --project /absolute/path/to/project --update
python3 scripts/install.py --project /absolute/path/to/project --update --apply
```

Updates require the previous manifest and refuse locally edited installed files.
Version `0.5.0` adds conditional plan review, release evidence and recurrence
prevention to the `0.4.0` profile/check-plan/handoff revision. Manifests hash every managed file, so even
same-version payload changes remain distinguishable. Profiles/native settings
remain manually owned and outside the managed payload.
There is no force-overwrite flag. New upstream files that conflict also stop the
whole preflight. A failure during writing can leave a partial installation;
rerunning checks contents rather than forcing an overwrite. Removed upstream
files are reported as a conflict, not deleted automatically. Byte-identical files
without manifest ownership also stop installation: inspect them, then explicitly
add `--adopt-existing` to the dry run and apply only if they should become managed.
This option cannot replace different contents. For interrupted/truncated writes,
follow [manual recovery](docs/security.md), not blind deletion or a force flag.

To uninstall, inspect `.codex/ai-workflow-install.json`, then remove only the
listed bundle files you no longer want and that manifest. Preserve your project
guidance, settings and any local edits. There is no background updater.

## Validation and Limits

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

These validate structure, paths, model assignments, installation behavior and the
snapshot helper. They do not prove that a language model obeys instructions.
Use [the runtime acceptance scenarios](docs/acceptance.md) in a disposable project
before trusting the workflow with real work.

See [the design report](docs/design-report.md) for the role-by-role analysis,
intentional differences from the reference workflow and verification boundaries.
The [verification record](docs/verification.md) separates completed checks from
client/runtime scenarios that still need an actual project session.
No third-party implementation or prompt text is bundled. A distribution license
for this original bundle has not yet been selected; public visibility alone is
not a license grant.
