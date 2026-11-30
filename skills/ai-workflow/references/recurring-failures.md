# Prevention for Demonstrated Recurrence

Read only when evidence shows the same failure mechanism recurring, not merely
two similar symptoms or one speculative risk. Link the occurrences and identify
the missed control: requirement/consumer analysis, check inputs/assertions, review
coverage or another evidenced gap. Do not blame model choice or add a role by default.

Choose the smallest checkable project-local prevention: normally a regression in
the existing suite. Show red on a safe reproducer of the failure and green on the
fix, with meaningful assertions and relevant boundary/recovery/repeat-execution
cases. For a non-code control, demonstrate that the proposed check rejects the bad
case and accepts the corrected one. If reproduction is unsafe or unavailable,
record that gap and proposed check; do not claim prevention is verified.

Use the existing task record as the one local record of occurrence refs, missed
control, prevention, red/green evidence and limits; link an existing project record
if it already holds this evidence rather than duplicating it. Review the prevention
with the fix using current checks. Do not weaken gates, hide failures, create a
per-ticket report/role or launch an unbounded repair loop.

Keep project details local. Promotion into generic skills is a separate change
requiring explicit approval and evidence that the same mechanism/control applies
elsewhere. One project's recurrence is not evidence of portability. An authorized
generic change uses original, non-private prose and its own checks/review.
