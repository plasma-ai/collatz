---
name: theory/g0_cycles/L2913_guarded_integral_domino_bound
desc: "An integer-preserving expansion of the long return (1,3,1,1) bounds the full decorated context language of guarded P/R/V cycles."
tags: []
sources: []
id: L2913
statement: |
  Put b=2^H, H>=0, and J_H={h in Z:b<=h<2b, h=3 mod4,3h+1>=4b}.
  Consider a primitive positive ordinary 3x+1 odd cycle whose literal
  first returns to J_H, with all states below 4b, have words
  P=(1,2), R=(1,3,1) or V=(1,3,1,1). Let a_h and z_h be its
  least and greatest hole, and assume 4a_h-3z_h>=19.
  Write n=#P+#R+2#V and let K be the number of physical odd steps.
  Conditional on L328's explicitly qualified logarithm inequality,
  n<2^34 and K<5*2^33=42949672960.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2913_guarded_integral_domino_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2913_guarded_integral_domino_bound/_proof|_proof]]: A jointly integral two-row expansion, ordered arithmetic branches and forced domino slots give a complete effective context bound.

[[theory/g0_cycles/L2913_guarded_integral_domino_bound/evidence/_index|evidence/]]: Exact inputs for the integral domino expansion, uniform context tail and two literal rational controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
inequality with its published-source, proof-unverified qualification]].
The [exact evidence](evidence/_index.md) checks the finite inputs to the
uniform tail and the stated literal controls. No independent tier is claimed.

The coordinate w=(h+5)/8 makes every hole an ordinary integer. The
long branch V factors into two rows with an ordinary integer middle point:
A(w)=(9w+5)/8 and B(w)=(9w-5)/8. The guard orders all
expanded branches. The resulting mechanical skeleton forces every AB
pair into a double-up slot, supplying a bound on full decorated contexts.
This includes arbitrarily many V labels; it assumes no sparsity of them.

**Qualified exclusion corollary.** The guarded family is empty if one
also consumes the published floor K>7.20*10^10 for every nontrivial
cycle. The exact source is Hercher's Corollary 24, Table 1, final all-m
row, with its
[[../library/hercher_2023_no_mcycles_91/_index|claims-checked standing
and unverified computational inputs]]. That row is independent of the
paper's corrected Theorem 21. This additional qualification belongs to
the exclusion corollary; the period bound does not use Hercher.

The guard is not proved for all ordinary P/R/V cycles. A retained
rational literal cycle violates it even while satisfying t>=1 and
the ordinary size inequality as real inequalities. Larger return
alphabets and general old suffixes remain open. This is not a proof
of L526 or a claimed strictly weaker keystone.

## Roadmap

The stated guarded P/R/V context bound is closed at author standing (tier 0, inheriting L328's published-source qualification; no independent review or Lean formalization). Establishing the guard for all ordinary P/R/V cycles and extending to larger return alphabets and general old suffixes remain open.
