---
name: theory/g1_tower/L3379_positive_bank_guard_gap
desc: "The exact positive-bank nonroot minimum can be exponentially cheaper than the prime-guard minimum on complete source contact lattices."
tags: []
sources: []
id: L3379
statement: |
  Let Lambda be a rank-two integer image lattice with a positive
  definite unique-lift coefficient metric Q, and let Y be an integer.
  For an unrestricted Gauss-reduced basis b1,b2, the minimum
  nu(Y)=min{||w||_Q:w in Lambda, Yw1+w2!=0} is ||b1||_Q
  if Yb11+b12!=0 and otherwise ||b2||_Q. It is no larger
  than the minimum mu over a|w1, a not dividing w2, for any
  prime a for which that guard is nonempty. On the complete
  odd-saturated full-source lattices of L3378 with
  a=3, eta=1, e=2, g=1 and every n>=6,
  nu_n(Y)<=68*2^n for every positive integer Y>=2, whereas
  mu_n>=(3/sqrt(50))*3^n. Thus there is no universal constant
  bounding the prime-guard minimum by the actual-positive-bank
  nonroot minimum, even on this explicit source family.
  The small direction has root -2; the signed control changes it
  to the positive root 2. No actual H1 realization is asserted.
status: proved
tier: 0
depends_on: [L3378]
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:37:10Z
---

# theory/g1_tower/L3379_positive_bank_guard_gap

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3379_positive_bank_guard_gap/_proof|_proof]]: Gauss reduction computes the bank-specific nonroot minimum; an explicit source packet forces an exponential prime-guard penalty.

[[theory/g1_tower/L3379_positive_bank_guard_gap/evidence/_index|evidence/]]: Exact author checks of the exponential guard gap and actual-bank nonroot selection, with signed and five-map controls.

***

Author-recorded, tier 0. The [proof](_proof.md) gives the exact
finite optimizer and an all-order exponential separation. The
[checks](evidence/_index.md) recompute the complete lattices and
compare actual-bank and formal-word examples. No independent review
or proof of L527 is claimed.

## Roadmap

The prime guard excludes every integer root. The smaller sufficient
family excludes only the original positive bank. A forbidden negative
root can create an artificial exponential cost in the former family.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/_index|The full-source continuation states the weaker sufficient cofinal estimate and its remaining gap]].
[[theory/g1_tower/L3350_root_pinned_quotient/_index|L3350 supplies the full-source precision and actual-integer lower ceiling]].
