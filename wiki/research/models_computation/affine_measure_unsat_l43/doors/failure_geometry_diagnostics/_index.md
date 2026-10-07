---
name: research/models_computation/affine_measure_unsat_l43/doors/failure_geometry_diagnostics
desc: |
  Dormant door: the minimal infeasible core as a sign-seeing
  diagnostic. D's cores concentrate on the odd-segment growth path
  while D''s plain core is {T2' corner, T5' corner} on the even
  branch — the UNSAT verdicts are sign-blind but the failure
  geometry is not. Open: turn core location into a systematic
  instrument for classifying WHERE a certificate class fails across
  the (m, b) rig family, rather than only whether.
tags: []
sources: []
status: dormant
created: 2026-07-23T18:20:00Z
updated: 2026-10-07T21:07:09Z
---

# research/models_computation/affine_measure_unsat_l43/doors/failure_geometry_diagnostics

[[research/models_computation/affine_measure_unsat_l43/doors/_index|..]]

***

**Dormant** (an instrument observed to work once, not yet a
program).

**The observation.** Both D and D' are UNSAT for both classes — the
verdict alone cannot see the sign. But the minimal infeasible cores
can: D's plain-affine core lies on the odd-segment growth path
(rows within {T1, T3, T6, T7} — the S1 -> S3 -> S1 route where the
c-phase pays the 3x growth), while D''s is {T2' corner, T5' corner}
on the even branch, where
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]]'s pivot flip
relocates the growth. The decision procedure therefore carries
strictly more information than its answer: the core's LOCATION is a
machine-readable fingerprint of which orbit segment defeats the
class, and it moves exactly as the sign moves.

**What is open.** Making the fingerprint systematic. Deletion-filter
cores are order-dependent and minimal rather than minimum, so
location claims must be stated up to that slack (the claim's own
full-mode legs re-derive cores with a fixed deterministic order for
exactly this reason). Candidate program: sweep certificate classes
against the general-(m, b) rig family (L42 supplies the one
tag-system cousin, D' for 3n-1, so further rigs need their own
harness tables; the transducer-side conjugation between (m, b) and
(m, -b) is claim
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]])
and tabulate
core locations — a class whose core stays put under the sign flip is
demonstrably blind to the datum that distinguishes the convergent
map from its divergent cousins, a sharper and earlier kill than
running the full decision on each rig.

**What would open it.** A second worked instance (any certificate
class beyond the affine family with cores extracted on both D and
D'), plus a stated invariant of core location that survives the
deletion-order slack.
