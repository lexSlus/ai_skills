---
name: ai-verify
description: Verify local changes with real checks and snapshot-bound evidence; optionally prepare release checks during review and verify an explicitly authorized live version after deployment.
---

# Verify the Actual Version

Read [protocol](../ai-workflow/references/protocol.md); reconcile the same CI plan
with native sources and actual coverage. Inspect commands/hooks before execution.

Default to local mode. For agreed release work, use the protocol's conditional
[deployed checks](references/deployed-checks.md); source snapshots are not serving identity.

## Local Mode

1. Identify repo/approved test environment. Report missing initial Git commit;
   never fabricate a base.
2. Run `python3 <this-skill>/scripts/snapshot.py --repo <worktree>` and record the
   JSON output; it reads Git/source without executing project code.
3. Run agreed checks; capture command/cwd/exit/result. Timeout, unavailable services
   or missing tools are not passes.
4. Repeat snapshot; explain drift and rerun affected checks.
5. Map evidence to criteria, not just exits. Use approved local/test UI environments;
   distinguish mocks/staging/production and untested environment behavior.

The helper hashes tracked/non-ignored untracked files, local edits, symlink target
text, executable bits, HEAD and index listing: staged-only changes alter it. Only
project-local ignore rules apply, not global ones. It excludes ignored files, other
Git metadata, dependency/service state and files outside the worktree; submodules
are refused. It detects drift, not tamper-proof security. Record relevant ignored
config/external state separately.

Store artifacts outside the snapshot or deliberately ignored locally; never
overwrite `.gitignore` for this skill. No secrets/private raw logs in committed reports.

Return snapshot, plan-linked results, criterion coverage, limits and stage-relative
status per protocol. Accepted exceptions never turn failed/missing checks into passes.
