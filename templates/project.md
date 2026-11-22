# Project Guidance for AI Workflow

Merge these facts into existing guidance, or save as AI_WORKFLOW.md and reference
it from AGENTS.md. Fill this in from evidence; do not guess commands or services.

## Scope and Architecture

- What the project does and its entrypoints:
- Shared helpers and conventions to reuse:
- Public interfaces and data contracts that must remain compatible:
- Areas excluded from the current task:

## Development and Verification

- Runtime/tool versions and setup commands:
- Exact tests, lint, typecheck and build commands, where applicable:
- Required local/test fixtures and service mocks:
- Dev-server command, test URL, test accounts and safe browser actions:
- Commands that contact external services, incur cost or mutate data:

## Repository and Publication

- How to determine the base branch and approved remote/account:
- Branch/worktree conventions and commit policy:
- Push/PR-triggered CI and possible deployment effects:
- Readiness checks and reviewers required by the team:

## Domain Extensions

- Project-specific skills and when to use each:
- Important domain invariants and their tests:

Keep secrets in the approved secret store, not in this document. Skill references
should be names/paths, not copied instructions. Do not grant permissions beyond
the user's task and the host policy.
