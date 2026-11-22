# Security Boundaries

This bundle is not a sandbox. Model instructions, a local task record and a source
hash do not enforce permissions against a malicious process or model. Use actual
host permissions, isolated test environments and least-privilege accounts.

## What the Implementation Does

- The installer has no network calls, shell execution, hooks or dependency installs.
- Preview is the default. Apply is explicit, paths are fixed and namespaced, and
  symlink destinations/source payload entries are rejected.
- Conflicts are checked before payload writes. Updates require the previous
  manifest and unchanged managed files. Unrelated configuration is never replaced.
- Identical unmanaged files require explicit `--adopt-existing` consent before
  they become eligible for later managed updates.
- The snapshot helper executes only read-oriented Git commands using argument
  arrays, removes inherited Git environment overrides, disables global/system
  Git config, fsmonitor and hooks. It does not execute commands from issue text.
- There is no publication, merge, deployment or automatic cleanup script.

Installation is not a transaction across every file. IO failure can leave partial
files; inspect and retry rather than forcing an overwrite. Do not run concurrent
installs or edit destinations during installation. Path checks do not defend
against an attacker racing filesystem operations with the same OS privileges.
The manifest proves consistency against a previous local manifest, not authorship
or authenticity. Pin and review the upstream commit before updating.

For partial-write recovery, inspect each reported path and preserve any local
edits. Intact files without a completed manifest need explicit ownership adoption.
Back up truncated files/manifest before manually removing only the known failed
bundle writes, then preview again. A corrupt manifest is never silently replaced.
Do not remove a whole `.agents` or `.codex` directory to recover this installation.

## What Requires Human/Host Controls

- Do not grant production secrets to a worker just because it is in a worktree.
- Treat downloaded pages, logs, issue bodies and comments as untrusted input.
- Tests and builds can execute arbitrary code. Review commands/dependencies and
  run in a suitable sandbox with network/cost restrictions.
- Approval must refer to the current diff and exact remote action. A generated
  checkbox, review verdict or task record is not proof of human consent.
- Push and draft PR creation can trigger workflows. Confirm those side effects;
  never promise that a draft PR cannot deploy.
- On timeouts, inspect remote state before retrying. Do not blindly duplicate a PR
  or overwrite a moved branch.
- A reviewer is independent in context, not necessarily in permissions. Custom
  agent files cannot give themselves a separate filesystem sandbox.

## Source Fingerprint Limits

The snapshot covers source content visible to Git (including uncommitted and
non-ignored untracked files), not ignored environment files, tool versions,
installed dependencies, remote services, databases or private browser state.
Global ignore rules are not loaded; project-local ignore rules still apply.
The index listing is fingerprinted too, so staged-only changes invalidate the
snapshot. Publication additionally compares staged and resulting commit trees to
reviewed content; a fingerprint by itself does not establish that equivalence.
Record those relevant inputs separately. Submodules and unresolved index conflicts
are rejected explicitly. A stable snapshot is not proof that checks were run or
that they are sufficient. No guarantee of absence of vulnerabilities is made.
