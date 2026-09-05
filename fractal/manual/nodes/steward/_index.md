---
name: nodes/steward
desc: |
  The steward type — the one template for every non-crew, non-scout
  node: five canonical step files (PREPARE, PLAN, EXECUTE
  detached on gpt-5.6-sol at max, AUDIT attached, COMMIT) deployed
  from one template per commissioning profile
  (fractal/nodes/steward_verify, _kernel, _compute, _general) with the
  profile's procedures fixed in source and the charge rendered from commission inputs.
  AUDIT is mandatory on every steward; PREPARE is always present, its
  behavior the profile's.
tags: []
sources: []
created: 2026-07-25T01:15:33Z
updated: 2026-09-05T00:05:38Z
---

# nodes/steward

[[nodes/_index|..]]

[[nodes/steward/steward__00_prepare|steward__00_prepare]]: The always-present
opening seat of the steward loop: recorded-template step check, then the
commissioning profile's fixed boundary behavior (isolation guard, lean resync,
input check, or mainline merge), then the stamped notes PLAN plans against.

[[nodes/steward/steward__01_plan|steward__01_plan]]: The steward's planning
seat: interrupted work adopted, PREPARE's notes and the audit ledger consulted
first, foundations re-read live, and the iteration's target posed with a
disk-checkable done-condition, priced in whole iterations.

[[nodes/steward/steward__02_execute|steward__02_execute]]: The steward's mission
seat, detached on the attack model (gpt-5.6-sol at max): the per-commission
charge worked cold from PLAN's brief, then the universal discipline — stamped
incremental record, printed artifacts over exit codes, bounded searches, fences
held, surface left gate-clean.

[[nodes/steward/steward__03_audit|steward__03_audit]]: The steward's mandatory
attached audit, before COMMIT every iteration — fable auditing the detached
attack model's product, the crew REVIEW pattern: refutation of the central
product per the profile's focus fill, verdict landed in the audit ledger the
moment reached, the audited-state fingerprint computed last as COMMIT's
finish-gate token.

[[nodes/steward/steward__04_commit|steward__04_commit]]: The steward's
commit-and-finish seat: compute killed, the profile's gates run, the
audit-coverage and refuted-requirement finish gates held, the commit landed
every iteration with the outbox liveness line, the finish never deferred.

[[nodes/steward/steward__profiles|steward__profiles]]: The steward template's
profile law and commissioning inputs: fixed PREPARE_PROFILE, AUDIT_FOCUS, and
GATES text across the four profiles (verify, kernel, compute, general), the
authoring contract for the per-commission EXECUTE_CHARGE, and the seed
verification procedure.

***

One page per step of the steward loop plus the profile reference. The deployable
step files are the four profile templates' (`fractal/nodes/steward_verify/`,
`fractal/nodes/steward_kernel/`, `fractal/nodes/steward_compute/`,
`fractal/nodes/steward_general/`), deployed per [[nodes/node_types|node_types]]
with the fixed procedures explained in
[[nodes/steward/steward__profiles|steward__profiles]]. Fractal refuses missing
required inputs at init; PREPARE checks the steps against the recorded template.
Literal braces in supplied data are valid. Each page is one step's doctrine.

PREPARE notes, iteration plans, execution records, the internal audit ledger,
and finish fingerprints are private runtime material under [[runtime|runtime]].
The durable deliverable is the commissioned mathematical contribution or
verification warrant, preserved with its exact subject under the
[repository verification standard](../../../../wiki/verification.md).

The loop is fixed at five files for every steward — no step is optional, AUDIT
least of all — and the profiles fix the step law. A commissioner picks a profile
(verify, kernel, compute, or general) and authors the EXECUTE_CHARGE inputs
under their contract; the other profile text is fixed in the template. Stewards
are `--no-sync` single-mission leaves: no SYNC step (radio rides PREPARE where
the profile allows it — the verify profile's inbox stays sealed — and the COMMIT
outbox line), no MANAGE (stewards spawn nothing), NODE.md carrying the mission
and the completion bar. EXECUTE — the one attack seat — pins `agent: codex` /
`model: gpt-5.6-sol` / `effort: max`, detached; every other seat pins
`agent: claude` / `model: claude-fable-5` / `effort: xhigh`, attached. Verify
commissioning (isolation, subscriptions, the report contract, pricing) remains
[[nodes/verify|verify]]'s ceremony; the template is the step law under it.
