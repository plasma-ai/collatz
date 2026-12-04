---
name: theory/models_computation/pair_trace/L6065_joint_integer_cone_hole
desc: "A fixed primitive pair has a rational cone realization at content eight but no integral one."
tags: []
sources: []
id: L6065
statement: |
  For the actual shortcut Collatz orbit of 27, let a_j be its successive
  odd times and c_j=2^(a_j-j). For q=(q_0,...,q_20), set
  Q=sum q_i X^i, F=sum c_j X^j, P=[QF]_{<=20},
  U0=3^20 P(2/3), V0=3^20 Q(2/3), E=U0+81V0, and impose
  sum_i q_i c_(20+ell-i)=0 for 1<=ell<=11. Let
  (u,v)=(21596477719,3126931225), so u+81v=2^38.
  The full integer image (E,V0,q_0) is exactly the set of integer
  triples with 2^41 dividing E and V0=q_0 modulo 2. A rational q
  exists with (U0,V0,q_0)=(8u,8v,8) and
  q_0>sum_(i=1)^20 |q_i|(2/3)^i. No integer q with strict dominance
  has (U0,V0)=(8u,8v), for any q_0. An integer strictly dominant q
  exists with (U0,V0,q_0)=(2856u,2856v,2856). Therefore the minimum
  numerical content among integer dominant forms with primitive pair
  (u,v) is a multiple of 8 in [16,2856], although its algebraic
  image minimum and a strict rational realization both have content 8.
status: proved
tier: 0
depends_on: [L6058, L6062]
created: 2026-10-28T06:00:00Z
updated: 2026-10-28T06:04:41Z
---

# theory/models_computation/pair_trace/L6065_joint_integer_cone_hole

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/_proof|_proof]]: An exact full-conductor cut excludes the smallest-content integer fiber and rounding repairs existence.

[[theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/evidence/_index|evidence/]]: Exact source rows, saturated images, rational duals, a complete conductor cut and integral repair witnesses.

[[theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/transport|transport]]: Exact image transport and integral repairs separate primitive precision from the remaining source-height price.

***

The [proof](_proof.md) refutes the implication from integer-image
membership and strict rational dominance to an integer dominant point
with the same evaluated coordinates. It also gives a constructive
larger-content repair. This finite result is author-recorded at tier 0,
without independent or Lean verification.

**Dependency roles.** [[theory/models_computation/pair_trace/L6058_original_source_positive_forms/_index|L6058 supplies the exact original carry error and the positive-form framework]].
[[theory/models_computation/pair_trace/L6062_integer_cone_price/_index|L6062 supplies the whole-cone error bound and the old primitive pair whose transport is tested here]].
L6062's width-11 minimizer uses a different primitive pair, so its
attainment at q_0=8 is consistent with this fixed-pair obstruction.

The [transport lemmas](transport.md) give integer-fiber rounding,
primitive precision repair, exact fixed-cone quality bounds and the
remaining original-source price obligation. [Executable evidence](evidence/main.py)
reconstructs the actual source, checks saturated images and rational
duals, recomputes the complete-conductor cut, and checks all retained
integer repairs and controls. Run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6065_joint_integer_cone_hole/evidence/main.py`.

## Roadmap

The stated finite content gap and explicit repair are proved at author
standing. The minimum between 16 and 2856 is not determined. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/positive_forms|positive-form sketch]] retains the missing uniform coefficient-price
bound as both degree and width grow on one fixed source. No all-start
JOIN, original-annulus estimate or counterexample to either follows here.
