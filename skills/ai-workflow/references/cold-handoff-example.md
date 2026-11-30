# Cold Handoff Example: Fresh Review

Synthetic, not a real project or executed evidence. Paths, hashes, identities and
results below are illustrative; replace them with accessible actual artifacts.
This optional example is not another required role instruction.

## Agreement and Sources

- Task P-12, original request saved at `/tmp/pages-evidence/request.md`: "For
  nonnegative item counts and positive page size, return ceiling page count;
  zero items returns zero. Preserve ValueError for invalid inputs. Add regression
  coverage. No publishing." Criteria C1: boundary counts; C2: invalid-input contract.
- Owned: `pages.py`, `tests/test_pages.py`. No dependency/API/CI changes.
- Native sources: `AGENTS.md`, `docs/page-contract.md`, `.github/workflows/test.yml`;
  manual `AI_WORKFLOW.md` links them. Approved plan: `/tmp/pages-evidence/plan.md`.

## Exact State and Evidence

- Worktree `/tmp/integer-pages`, branch `fix/page-boundary`, base/HEAD
  `1111111111111111111111111111111111111111`; only the two owned paths dirty.
  Before/after checked `source_sha256`:
  `2222222222222222222222222222222222222222222222222222222222222222`.
- Complete patch: `/tmp/pages-evidence/change.diff` (base-to-HEAD + staged/unstaged
  diff + new-file contents/modes); inspect actual worktree as well. Delta: replace
  truncation with integer ceiling; test zero/exact/remainder and invalid inputs.
- CI plan P-12/r1, source base above, no dirty workflow/config. Intended inputs are
  the full dirty task diff, not just `HEAD`:

| ID / source | Trigger / inputs | Local execution / coverage | Limits / evidence |
| --- | --- | --- | --- |
| T1 / `test.yml`, `AGENTS.md` | PR to default branch, no path filters, Python 3.11 | `python3 -m unittest discover -s tests -v`, cwd `/tmp/integer-pages`, Python 3.11, offline, no hooks/services; loads both dirty paths | exit 0, 8 tests; C1/C2; `/tmp/pages-evidence/tests.txt`, same snapshot above |
| T2 / `test.yml` hosted Linux job | PR only, same paths/runtime/suite | CI-only: local macOS cannot establish hosted Linux execution | Not run, pending PR; owner: coordinator after separately approved publication |

- T1 evidence includes command/runtime and before/after snapshot JSON. No hosted
  pass claimed. Team rules permit T2 deferral until a draft exists.
- Independent review: pending; writer W1 (actual model recorded in evidence) stopped.
  `independent review: READY`, tests T1 passed, review not yet done; `draft proposal:
  BLOCKED` until independent review clears this snapshot. Repair cycles used: 0/2.

## Delta and Next Actor

- Since plan: only two owned files changed and T1 completed; no scope/CI drift.
- Next: separate reviewer R1 reads original request/native sources and actual diff
  before the writer's assessment; checks C1/C2, CI-plan applicability and T1 evidence.
  Reviewer may run narrow offline checks; may not edit. Report actual model/snapshot,
  findings and limits. Missing artifacts or changed snapshot require reconciliation.
- If review clears unchanged source: coordinator may assess `draft proposal: READY
  (local; T2 pending)`, not merge-ready. No commit/push/PR consent exists. Ask the user
  separately with destination/diff/CI effects if publication is desired. Never merge.

On the next resume, replace this state with the review outcome and any new delta,
not the full review transcript. Changed code returns to the same writer, then
affected checks and fresh independent review; keep the repair count.
