---
name: theory/g1_tower/L3212_rational_stretch_normal_gap
desc: An exact long rational approximation determines two normal cuts and excludes every intervening cut.
tags: []
sources: []
id: L3212
statement: |
  Let f be a rational-coefficient formal power series, and let coprime
  P,B in Q[q] have P(0) nonzero,
  r=max(deg P,deg B)>=1 and finite K=ord_q(Pf-B)>2r.
  In the approximant modules M_N={(A,C):Af-C=0 mod q^N},
  whose reduced row degrees sum to N, the cuts N=2r and
  N=2(K-r) are normal (both reduced degrees equal N/2).
  No integer cut strictly between them has both reduced degrees N/2.
status: proved
tier: 0
depends_on: [L3187]
created: 2026-10-27T13:27:35Z
updated: 2026-10-27T13:27:35Z
---

# theory/g1_tower/L3212_rational_stretch_normal_gap

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3212_rational_stretch_normal_gap/_proof|_proof]]: Low-degree rows exclude interior balance; cross determinants and coprimality force balance at both endpoints.

***

**Standing.** Author-recorded proof, tier 0. This is an exact module statement;
it does not require an integer realization of the series.

**Dependency role.**
[[theory/g1_tower/L3187_cofinal_rank_two_returns/_index|L3187 supplies predictable degree and the reduced degree-sum identity]].
The [proof](_proof.md) uses polynomial coprimality and exact discrepancy order.

For 96 depth-eight SG1 blocks followed by depths 9,10,11,..., take
\(P=1-2q^8,\ B=q^8,\ r=8,\ K=776\). The consecutive normal cuts are
16 and 1536. Their source horizons are 19 and 1664. Thus short local good
resets do not themselves force nearby normal cuts.

The
[[theory/g1_tower/L3204_paid_periodic_continuation/_index|paid repeated-period certificate]]
handles the displayed plateau after the full prefix. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/_index|nonlocal grouped construction]]
also crosses its normal gap in finite full-norm tests.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence/_index|rational-gap evidence]],
which reconstructs the coprime polynomials, exact discrepancy and both endpoints.

## Roadmap

The gap formula is proved at author standing. An arbitrary long rational
stretch still needs a root-aware, fully charged certificate; the periodic
example alone does not supply one.
