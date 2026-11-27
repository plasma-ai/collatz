---
name: theory/g1_tower/L3605_ordered_primitive_packing_obstruction
desc: Even strictly ordered exponents and disjoint primitive binary runs have infinite unit-weight capacity at threshold eight and a single endpoint price of one hundredth.
tags: []
sources: []
id: L3605
statement: |
  Fix any positive odd integer M. Let Q_A(M) maximize sum_j(ell_j-8)_+
  over maximal binary one-runs [l_j,K_j) of 3^(a_j)M-1 with
  0<=a_1<...<a_r<=A, K_j<=l_(j+1), and canonical offsets
  c_j=(2^(K_j)-3^(a_j)M) mod 2^(K_j+1) prime to three, the empty
  packing allowed.
  Then liminf_(A->infinity) Q_A(M)/A is at least
  4448354240915/421285746180096 > 1/100.
  Hence sup_A(Q_A(M)-A/100) is infinite at every fixed M.
  Each chosen run has unit weight. The statement does not assert this
  for vanishing global rank weights, actual phase ranks, threshold twelve,
  or a packing constrained by the orbit's carry ancestry.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:45:38Z
updated: 2026-10-26T23:45:38Z
---

# theory/g1_tower/L3605_ordered_primitive_packing_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3605_ordered_primitive_packing_obstruction/_proof|_proof]]: A finite tripling transfer gives a positive mean reward in disjoint leading-bit tiles, and irrational rotation repeats those tiles at each fixed bank.

[[theory/g1_tower/L3605_ordered_primitive_packing_obstruction/evidence/_index|evidence/]]: Exact dyadic transfer counts establish the capped tile mean, with a separate refined-grid check on small partitions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) combines a
finite exact dyadic transfer calculation with an elementary irrational
rotation limit. The calculation is rerun by the
[[theory/g1_tower/L3605_ordered_primitive_packing_obstruction/evidence/_index|local
evidence]]. No statistical inference or unbounded exponent scan is used.

This strengthens the
[[theory/g1_tower/L3602_shared_exponent_price_obstruction/_index|unrestricted
history obstruction]] for one concrete repair: time order, spatial
disjointness and primitive ternary heads still do not make this unit-weight
source finite. The selected run need not be the longest run at its phase.
Consequently actual rank weights cannot be dropped when using this result.

The [[theory/g1_tower/L3606_ranked_spatial_packing/_index|globally ranked
spatial resource]] retains vanishing weights and lies outside this
obstruction. Its cofinal paid-creation problem is open.

## Roadmap

The specified source-finiteness repair is false at threshold eight. No
H1 orbit or general binary-energy impossibility is asserted.
