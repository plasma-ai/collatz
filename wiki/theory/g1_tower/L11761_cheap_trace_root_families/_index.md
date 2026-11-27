---
name: theory/g1_tower/L11761_cheap_trace_root_families
desc: "Actual trace sources have saturated cheap contact families with rank-one prescribed-clock evaluation."
tags: []
sources: []
id: L11761
statement: |
  For every k>=3 and 3<=C<=k+19, with the central one-flip trace source,
  j=4k+42-C and either prescribed clock w=2^(2k+25)/a^(2k+18), a=3 or5,
  there is a rank-j saturated integer sublattice of the complete K_h,
  h=(4^k-2)/2+2k+21, having a basis of coefficient-primitive pairs with
  nonzero evaluations all on one rational line and with polynomial rank two.
  Its basis norms are <=(j+1)(1+A+B)2^H0, where H0 is the explicit lower-grade
  Minkowski bound in the proof. For C(k) tending to infinity those logarithms
  are o(k(4^k-1)). The common primitive cross residual contains BX-A and has
  degree <=C. This refutes universal cheap-family separation, not the
  existential calibrated separation target.
status: proved
tier: 0
depends_on: [L10758, L11743, L11744, L11745]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:01:14Z
---

# theory/g1_tower/L11761_cheap_trace_root_families

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11761_cheap_trace_root_families/_proof|_proof]]: Actual trace sources have saturated cheap contact families with rank-one prescribed-clock evaluation.

***

**Standing.** Author-recorded, tier 0. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 supplies full rank at the lower grade]]; [[theory/g1_tower/L11743_two_window_contact_grade/_index|L11743 excludes a large polynomial rank-one space]]; [[theory/g1_tower/L11745_one_flip_partner_defect/_index|L11745 pays complete covolume]]; [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|L11744 supplies the minima and module-dimension arguments]].

**How to verify.** Read the [complete argument](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/_index|exact finite evidence and its limitations]].
The evidence command is `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/main.py`,
run from the repository root. A finite check establishes no cofinal estimate.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/argument|boundary-fiber argument]] states the consequence for
[[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|the calibrated separation target]] and keeps ordinary-positive-integer
H1 acquisition separate. The proposition itself has no remaining proof obligation at its recorded scope.
