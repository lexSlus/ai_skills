---
name: ai-verify
description: Verify a code change with actual project checks and snapshot-bound evidence, distinguishing passed, failed, missing and inapplicable checks before review or publication.
---

# Verify the Actual Snapshot

Read the shared [protocol](../ai-workflow/references/protocol.md). Discover checks
from the approved plan, project guidance, manifests and CI. Inspect commands and
their hooks before running them. Never invent a universal test command.

1. Identify the repository and approved test environment. If there is no initial
   Git commit, report that prerequisite; do not fabricate a base revision.
2. Run `python3 <this-skill>/scripts/snapshot.py --repo <worktree>` and record the
   JSON output. This only reads Git/source state; it does not execute project code.
3. Run the actual agreed checks. Capture command, cwd, exit status and concise
   results. A timeout, unavailable service or missing tool is not a pass.
4. Repeat the snapshot. Source changes invalidate the preceding checks unless the
   precise effect is understood and the affected checks are rerun.
5. Map evidence to acceptance criteria, not just a green process exit. For UI use
   an approved local/test browser environment; for integrations distinguish mocks,
   staging and production. Note any environment behavior that remains untested.

The helper hashes tracked and non-ignored untracked files, including local edits,
symlink targets as text, executable bits, Git HEAD and the index listing. Staged-only
changes therefore alter the fingerprint. Global ignore rules are not loaded;
project-local ignore rules apply. It excludes ignored files, other Git metadata,
dependency/service state and repository files outside the worktree (for example
submodule contents). It refuses submodules rather than
claiming to cover them. It is a drift detector, not a tamper-proof security gate.
Ignored configuration and relevant external state must be recorded separately.

Store artifacts outside the source snapshot or in a deliberately ignored local
location. Do not overwrite `.gitignore` to accommodate this skill. Keep secrets
and private raw logs out of committed reports.

Return the exact snapshot, commands/results, criterion coverage and remaining
limits. A failed required check blocks readiness unless the user explicitly
accepts an accurately reported exception; it never becomes a reported pass.
