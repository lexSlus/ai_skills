# Optional Post-Release Evidence

Read only for warranted, agreed release verification. Use existing project tests
and the same task record/CI plan; no new agent, runner, scheduler or default polling.

## Prepare During Review

Choose API and/or UI checks only when they address a release risk: specify the
criterion, real expected response/visible behavior, failure signal and evidence to
capture. Review commands, browser navigation, redirects, authentication and
background requests for business writes, data exposure, traffic and cost. GET and
opening a page are not proof of read-only behavior. Use safe local/staging inputs
within existing approval; mocks/staging never count as live evidence. Changes to
code/tests return through applicable checks and independent diff review.

In the existing handoff, reference the check-suite revision, expected release and
relevant components/config, identity source, target/tenant, actions, safety review,
request/time/cost limits and stop conditions. Save and stop while deployment is
pending; do not keep agents alive to wait. Preparation or a green CI run grants no
live access and is not smoke evidence.

## Authorize and Identify

After the owner confirms deployment, obtain separate explicit live authorization
for target/environment, tenant/account, expected version, exact actions (including
identity probes), credentials/access scope and request/time/cost budget. Include
UI background requests and redirects in that scope. Deployment/publication consent,
stored credentials and a task-record status are not authorization. If confirmation
needs a live query, get that query separately authorized before executing it.

Before smoke, safely establish what actually serves the target: expected versus
observed artifact/version for each relevant frontend, API, worker or other component
and behavior-affecting config/flags. A branch SHA, merged PR or build job alone does
not identify deployed artifacts; account for squash commits and caches. Use trusted
release/serving evidence and record its limits, timestamp and provenance. The local
snapshot helper identifies the check suite, not the remote deployment.

Unknown identity or a mismatched/pending release blocks smoke; report BLOCKED rather
than claiming the changed release passed. Mixed rollouts need an explicitly bounded
cohort/version scope and observation window within the approved budget. Never
extrapolate a canary result to unobserved replicas, tenants or components. If the
required scope cannot be identified, stop; do not poll indefinitely for convergence.

## Execute and Report

Run only authorized safe read-only checks against the real application backend.
UI interactions (such as opening a result tab or checking text) are allowed only
when explicitly scoped, inspected as nonmutating including background traffic and
redirects, and fully within budget. Unknown safety fails closed: no exploratory
clicks, side effects, business writes, unscoped network, fault injection, automatic
retry, repair or rollback. Use staging for write flows. Stop on unexpected redirects,
background writes, scope/identity drift or exhausted budget; any later execution
needs an explicit decision and remaining/new scope and budget, not a hidden retry.

Bind observations to target/tenant, expected and actual serving identities/config,
cohort/window, time, actions and check-suite commit/snapshot. Revalidate identity
within the authorized probe budget at the end; if that cannot be done, report the
limit. Minimize/redact evidence; do not retain credentials, auth state or raw private
traces/screenshots in the portable bundle.

Use PASS only for covered assertions on the identified stable scope; FAIL for
observed assertion failures; BLOCKED for unmet prerequisites; INCONCLUSIVE for
incomplete coverage or mid-run identity/config drift. Prior evidence becomes STALE
when relevant versions/config/suite/scope change, not a current pass. Preserve every
observed failure even if drift also makes release attribution inconclusive or a
later separately authorized run passes. Report CI, local and deployed outcomes
separately. No result grants permission to deploy, retry mutations or roll back.
