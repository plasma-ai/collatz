---
name: theory/g0_cycles/L8663_periodic_shift_obstruction
desc: "L8663: No fixed-period shifted logarithm supplies the required exponent-gap inequality on all literal integer edges."
id: L8663
statement: >-
  For every integer M>=1 there are no real numbers alpha_0,...,alpha_(M-1)
  such that H(n)=log_2(n+alpha_(n mod M)) is defined on all odd integers
  n>=5 prime to three and e-log_2(3)<=H(n)-H(m) for every pair of
  such integers with 3n+1=2^e m and e>=1. The impossibility still holds
  if the domain and edge inequalities are required only above any fixed
  lower cutoff.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:01:44Z
updated: 2026-10-28T05:01:44Z
---

# theory/g0_cycles/L8663_periodic_shift_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8663_periodic_shift_obstruction/_proof|_proof]]: A same-residue expanding edge and a locally realizable contracting residue cycle force contradictory shifts.

***

The [proof](_proof.md) constructs incompatible inequalities on actual
integer edges for every period. Its local-edge argument does not assume
an integer cycle exists.

**Standing.** Author-recorded, tier 0. This obstruction concerns the
displayed potential class. It leaves full-value and matching-dependent
inequalities open.

## How to verify

For M=18, the literal edges 35 to 53 and 1493 to 35 already contradict
the two constraints on alpha_17. The general argument uses a rational
residue cycle whose individual edges all have arbitrarily large literal
integer realizations. The
[[research/g0_cycles/shared_integer_values/literal_matching/evidence/_index|evidence entry point]]
reconstructs realizations for eleven periods with both dyadic and ternary
factors.

## Roadmap

No gap remains in this class obstruction. The
[[research/g0_cycles/shared_integer_values/literal_matching/failures|repair analysis]]
retains the exact full matching in place of a fixed-period shift.
