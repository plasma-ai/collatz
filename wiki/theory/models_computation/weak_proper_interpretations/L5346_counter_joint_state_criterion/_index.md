---
name: theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion
desc: "A four-state length control reduces a clamped-counter certificate to explicit invariant-set obligations."
tags: []
sources: []
id: L5346
statement: |
  For W(n)=floor(log_2 n)+p_0(n), with nonnegative digit-updated counters and (G_0(p))_0>=p_0-1, properness and every even weak inequality hold. The exact length-difference state delta(m) takes values 111,112,122,222 and has updates D_0(a,b,c)=(a,a,b), D_1(a,b,c)=(b,c,c). Four sets of counter quadruples containing the actual initial tuple, closed under the actual binary updates, and satisfying 1-delta_2+(G_1(a))_0-d_0>=0 certify every odd weak comparison. No existence of such invariant sets or of a complete certificate is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T03:07:43Z
updated: 2026-11-17T00:21:39Z
---

# theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/_proof|_proof]]: Author argument with exact hypotheses, positive-integer comparisons, and explicit scope.

[[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/evidence/_index|evidence/]]: Exact four-state recurrence, actual comparison rows, and rational replay of sparse finite fits and counterexamples.

***

## Meaning

This is a sufficient verification interface for the [[research/models_computation/weak_proper_interpretations/counter_construction|counter construction]]. Its finite length control is exact. No floored min/max counter satisfies it, by [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]], nor any monotone, nonnegative counter family with the translation inequality, by `Collatz.L5980.not_weak`; other counter dynamics are not excluded. [[theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/_index|The tail and plateau failures]] explain why passing finitely many comparisons is insufficient.

[[theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/_index|One-digit cycle growth and the leading-state decrease]]
are necessary restrictions on a candidate in the sparse floored min/max
format. They do not supply the invariant sets. The evidence retains 22
failed rational fits and 30 exact finite necessary formulas, including
the unresolved weak-zero three-counter case with a genuine minimum.

## Standing and verification

Author-recorded, tier 0. The [proof](_proof.md) has no independent whole-statement examination. No proof of orbit boundedness or refutation of it is claimed.

The finite evidence checks the stated identities and witnesses; it does not certify the universal prose argument. Run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/evidence/main.py`
from the repository root. Inputs are resolved relative to the checker, and the checks remain active under `python -O`.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The [[research/models_computation/weak_proper_interpretations/_index|weak proper value construction]] remains open.
