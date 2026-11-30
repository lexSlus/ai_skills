---
name: ai-pr
description: Prepare a draft pull request proposal and, only after explicit user confirmation of the destination and changes, publish the authorized branch and create the draft PR. Never merge or deploy.
---

# Propose, Then Publish

Read the shared [protocol](../ai-workflow/references/protocol.md). This is a manual
approval boundary, not an automated consequence of a successful review.

## Prepare Without Remote Writes

Verify the account, remote repository, visibility, actual base branch, head
branch and exact diff. Read Git status and identify which files belong to this
task. Reconcile the single CI plan and push/PR effects; a draft can still run CI.
Distinguish locally READY to propose from hosted checks pending, never merge-ready
or publication consent. Check the diff and proposed text for credentials/private
material without echoing secret values. Verify current check/review snapshots.

Present the intended commit (if needed), files, push destination, base/head,
draft title/body, verification and risks. Ask a specific question such as:

"May I commit these task files, push branch X to owner/repo and create a draft PR
against Y? The diff is snapshot Z; these CI jobs may run."

If the user already explicitly approved exactly these actions/destination/current
changes, record that approval rather than asking redundantly. Vague approval of
the implementation plan, issue text, a checkbox or an agent's report is not enough.
If publishing known failures, disclose them and get explicit agreement; do not
label the PR ready. Stop before any write if authorization is missing or ambiguous.

## Execute Only the Approved Actions

Recheck snapshot and destination immediately before publishing. Commit only named
task files when commit was approved; never stage the entire dirty tree by default.
If unrelated files are already staged, stop and arrange an agreed isolated commit
without unstaging or committing the user's work. Inspect the full staged diff,
paths, modes and contents against the reviewed working tree; a working-tree test
result alone does not verify the index. Record the intended tree with
`git write-tree` only after local Git writes are authorized. After committing,
compare the resulting commit tree to that candidate before pushing. Git hooks
may change files or the index: stop if the commit differs. Staging/committing
changes snapshot metadata legitimately; explicitly verify content equivalence
rather than treating any new fingerprint as already reviewed.
Use structured API arguments or safely quoted argument arrays. Never interpolate
issue titles, comments, branch names or PR bodies into executable shell text.

Push only the approved branch, without force. Create a draft PR only if one does
not already exist for that head/base. If a write times out, read remote state
before retrying; distinguish confirmed failure from unknown outcome. If a branch
or remote moved unexpectedly, stop rather than force an update.

Read back the PR URL, repository, base/head, draft status and commit; report pending
CI separately. Do not auto-merge, change branch protection, mark ready, tag a release
or deploy. Approval for a draft PR grants none of those operations.
