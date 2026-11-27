---
name: theory/g1_tower/L3606_ranked_spatial_packing
desc: Globally ranked disjoint binary intervals admit a finite shared-exponent resource and a positive-toll reset with independently chosen phases.
tags: []
sources: []
id: L3606
statement: |
  Let M be a positive odd integer, s>=0 an integer, p>0, and
  w_1>=w_2>=...>=0 with w_1 finite and w_r tending to zero. A packing
  consists of binary all-one intervals [l_j,K_j) in 3^(a_j)M-1,
  with 0<=a_j<=a_(j+1)<=A and K_j<=l_(j+1). Rank their lengths
  decreasingly and give the packing value sum_r w_r(ell_r-s)_+.
  Define P_(w,s,p)(M) as the supremum of this value minus p*A over
  integer endpoints A>=0 and all such packings, the empty packing allowed.
  Then P is finite, attained and nonnegative; it contains the corresponding
  single-phase rank-weighted envelope. If w_1=1, S=sum_(r>=2)w_r<infinity,
  w^+_r=w_(r+1), and positive odd B,m,A0 satisfy
  2^k m=3^o B+A0 with k>=1, o>=0 and 0<A0<2^k, then
  P_(w,s,p)(B)>=(k-bit_length(A0)-s)_+-p*o
                +P_(w^+,s,p+2S)(m).
  Also P_(w,s,p)(3^d m)<=P_(w,s,p)(m)+p*d for every integer d>=0.
  These are finite-resource and reset assertions, not an H1 loss bound.
status: proved
tier: 0
depends_on: [L3580]
created: 2026-10-26T23:45:38Z
updated: 2026-10-27T01:46:26Z
---

# theory/g1_tower/L3606_ranked_spatial_packing

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3606_ranked_spatial_packing/_proof|_proof]]: Disjoint spatial support bounds total length, fixed-dimensional arithmetic bounds each long interval, and trimming preserves a paid ordered reset.

[[theory/g1_tower/L3606_ranked_spatial_packing/evidence/_index|evidence/]]: Exhaustive two-rank optima, interval trimming, paid finite resets, and matched endpoints on a certified deep pd chain.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) consumes
L3580's fixed-dimensional run bound. It does not assume an estimate
uniform in the number of selected intervals.

**Role.** This expands the
[[theory/g1_tower/L3600_vanishing_rank_energy/_index|single-phase envelope]]:
upper intervals may use different phases while one endpoint pays the
exponent price. Spatial disjointness and a single global rank ordering
are both retained. The
[[theory/g1_tower/L3605_ordered_primitive_packing_obstruction/_index|unit-weight
ordered-packing obstruction]] does not apply to vanishing global weights.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing|whole-L527
packing sketch]] gives the resulting signed cofinal supplier. That supplier
is open. A larger source resource does not itself prove cheaper resets.

**How to verify.** Read the interval-trimming and ordering arguments, and
run the [[theory/g1_tower/L3606_ranked_spatial_packing/evidence/_index|exact
finite checks]]. They include exhaustive two-rank optimization, positive
toll transport, and the matched deep-pd control. Finite endpoints in those
tests are not infinite-envelope cutoffs.

## Roadmap

Finiteness and the paid reset are held at author standing. Accumulated
loss along one fixed positive-integer H1 orbit remains unproved.
[[theory/g1_tower/L3609_common_cut_packing_reset/_index|A common spatial
cut]] gives a stronger paid reset and removes its summability restriction.
[[theory/g1_tower/L3607_reset_remainder_lower_bound/_index|The necessary
next-reset lower bound]] is compatible with that obligation: an arithmetic
upper bound below it would exclude H1. No general impossibility of such
a potential proof follows from the reset identity.
