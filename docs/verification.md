# Verification Record

## Conditional Routes Revision 0.5.0

2026-11-29, local macOS with Python 3.14.7:

- `python3 scripts/validate.py`: PASS, exit 0.
- `python3 -m unittest discover -s tests -v`: 39 tests passed, exit 0.
- `git diff --check`: exit 0, no whitespace errors.
- Existing tests cover payload installation, repeat-install/update idempotency,
  conflict/drift refusal, native-setting preservation and snapshot behavior. The
  installer, snapshot helper, CI gates and model assignments are unchanged.
- Conditional references add plan review, authorized version-bound release checks
  and local recurrence prevention. Positive/negative behavioral examples are in
  [acceptance](acceptance.md); these examples were not executed as agent scenarios.
- No new automated behavioral enforcement is claimed: validation checks structure,
  not instruction compliance. No live service, browser flow or real client install
  was exercised. Coordinator-led cold/install scenarios and independent review
  remain separate, pending evidence.

Python 3.11 and hosted CI were not run for this revision. Local tests cannot prove
production behavior, agent/model availability or that a serving version is correct.
The source fingerprint and unchanged offline context-audit results belong to the
exact final handoff, not an inferred deployment or approval.

## Portable Handoff Revision 0.4.0

2026-11-29, local macOS with Python 3.14.7:

- `python3 scripts/validate.py`: PASS, exit 0.
- `python3 -m unittest discover -s tests -v`: 39 tests passed, exit 0 (baseline: 37).
- Focused installer suite: 21 tests passed, exit 0.
- `git diff --check`: exit 0, no whitespace errors.
- New disposable two-project test runs native unittest and doctest checks, installs
  the same bundle in both, updates only one with a same-version payload delta,
  checks manifest hashes, and preserves both native rules/profiles/config/CI plus
  the other's managed bytes, timestamps and manifest. Repeat update is unchanged.
- No installer or snapshot-helper behavior, agent roles, dependencies or CI gates
  changed. No real client installation or publication was performed.

Python 3.11 is unavailable locally; this revision has no hosted CI evidence.
Independent coordinator review and fresh-client behavioral acceptance remain
pending. Fixture/static checks do not establish LLM compliance. Context comparison
is performed separately by the coordinator, not by tooling in this bundle.

## Earlier Baseline (Not Evidence for 0.4.0)

Date: 2026-11-22. Tests used disposable local repositories; no production data or
credentials were needed. This report describes observed checks, not a guarantee
about every future agent run.

### Automated Checks

- Python 3.14.7 on macOS: `python3 -m unittest discover -s tests -v` passed all
  37 tests, exit 0.
- `python3 scripts/validate.py` passed, exit 0: seven skills, six agent profiles,
  explicit model/effort assignments, local references and Python syntax.
- The locally supplied Codex skill validator accepted all seven SKILL.md files.
- Workflow YAML parsed successfully; permissions are contents-read only and
  checkout/setup-python references are pinned to inspected official commit SHAs.
- [The first hosted CI run](https://github.com/lexSlus/ai_skills/actions/runs/45046653409)
  passed both matrix jobs, Python 3.11 and 3.14, on implementation commit
  `52eea13de50bb15ff8b401a61f420d8fa277a75a`. Each ran bundle validation and all
  37 tests. All 34 published file blobs matched the reviewed local contents.
- Bundle text was checked for whitespace errors and accidental project-specific
  material. No credentials or private project data are included.

Coverage includes preview without writes, preservation of existing guidance and
config, conflicting files, symlinks, explicit ownership adoption, managed updates,
changed destinations, corrupt manifests, removed upstream files, untracked source,
deletions, executable bits, index-only changes, submodules, fsmonitor suppression
and inherited Git configuration/repository isolation. Partial IO failure is not
transactional; the recovery limits remain documented in [security](security.md).

### Independent Bundle Review

A separate reviewer found four issues in the first draft: Git fsmonitor execution,
test-fixture escape through inherited Git variables, missing staged-content
binding, and silent ownership adoption of identical files. All four were fixed
with regression coverage or explicit publication checks. Follow-up review reran
the 37 tests and independent reproductions, confirmed the fixes and found no
remaining blocker within that scope. An index-description mismatch was also
corrected. This is a scoped review, not a security certification.

### Native Agent Pilot

A disposable integer-pagination bug exercised the installed instructions with a
primary coordinator, a separate builder requested as `gpt-6.1-sol`, and an
independent reviewer requested as `gpt-6-astra`. The tool calls explicitly selected
those model IDs. Agents' statements about their own identity are not independent
backend attestations.

1. Baseline tests passed; new boundary regressions failed on the original bug.
2. The builder changed only the function and its tests. Five tests then passed.
3. An unrelated pre-existing user edit remained byte-for-byte unchanged.
4. Independent review passed the same five tests and checked 100,100 integer
   combinations against a separate oracle, plus five invalid-input cases.
5. Reviewer snapshots matched before/after; no blocking findings were reported.
6. No pilot commit, push, PR or network write was performed by either helper.
   The initial fixture commit was created by the coordinator before the pilot.
7. After snapshot-helper hardening, the installed bundle was updated in place;
   all five tests passed again and before/after snapshots matched.

This verifies a bounded handoff, not every scenario in
[the acceptance matrix](acceptance.md). The initial pilot used the initial
fingerprint format; the final helper was subsequently covered by regression tests
and the installation/update check above.

### What Is Not Claimed

- Automatic discovery/invocation of custom TOML profiles in a fresh client session
  was not tested. The native delegation tool used explicit model arguments and
  explicit installed skill/profile paths. Static profile validation is separate.
- The local Codex CLI wrapper could not start because its platform binary was
  missing. It was not repaired as an unrelated machine configuration change.
- Python 3.11 was not available locally; its verification was performed in the
  hosted CI run linked above. Later revisions need their own current CI results.
- No UI/browser flow, high-risk migration, real remote PR publication, timeout
  recovery, production deploy or hostile concurrent filesystem attack was tested.
- Instructions do not technically enforce least privilege, concurrency or consent.
  Host controls and explicit client configuration are still required.
- No global installation, global model change or other project's configuration
  change was made. Project-specific domain skills are deliberately absent.
