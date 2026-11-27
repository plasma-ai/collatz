---
name: theory/g1_tower/L3607_reset_remainder_lower_bound
desc: A second paid reset gives an exact lower bound on accumulated remainders, without constituting a barrier to an independent arithmetic upper bound.
tags: []
sources: []
id: L3607
statement: |
  Let X_i,g_i,H_i,c_i be real numbers with X_i>=g_i+H_i, for
  0<=i<=j, and put R_i=X_(i+1)-c_i-H_i for 0<=i<j. Then
  X_0+sum_(i<j)(c_i-g_i+R_i)=X_j+sum_(i<j)(X_i-g_i-H_i),
  and sum_(i<j)R_i>=sum_(i<j)(g_(i+1)-c_i)+H_j-H_0.
  In the L3606 packing reset with w_r=2^(1-r), p=1/100, fixed integer s>=0,
  g_i=(k_i-bit_length(A_i)-s)_+-p*o_i-1,
  H_i=P_(w^+,s,p+8/5)(m_(i+1)), and c_i=p*d_(i+1), every
  hypothetical positive-integer H1 orbit satisfies
  liminf sum_(i<j)R_i/(e_j-e_0)>=1-3log2(3)/5-p.
  The same lower bound holds for the all-run price spread in the proof,
  interpreted as nonnegative extended values. These are necessary
  inequalities under H1, not refutations of sufficient arithmetic upper
  bounds that would exclude H1. [map: shortcut T]
status: proved
tier: 0
depends_on: [L1452, L1453, L3606]
created: 2026-10-27T00:51:48Z
updated: 2026-10-27T00:51:48Z
---

# theory/g1_tower/L3607_reset_remainder_lower_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3607_reset_remainder_lower_bound/_proof|_proof]]: Exact reset algebra, a shifted complete-pd window, and the logical scope of the resulting lower bound.

***

**Standing.** Author-recorded, tier 0. The elementary identity and its
conditional H1 specialization are proved in [_proof.md](_proof.md).
No positive-integer H1 orbit is constructed or excluded.

**Dependency roles.**
[[theory/g1_tower/L3606_ranked_spatial_packing/_index|L3606 supplies the finite
packing and its paid reset]];
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies the
positive complete-stretch toll estimate]]; and
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies the
shifted exit-window mass bound]]. The
[[theory/g1_tower/_index|G1 area]] contains the whole target.

**Use and limit.** Keeping the next high-price supremum gives a stronger
necessary bound than replacing it by phase-zero energy. The resulting
identity cannot by itself establish a useful upper bound on its remainder.
It also cannot prohibit such an upper bound from using further arithmetic.
A finite initial resource and an incompatible drift estimate are precisely
how a potential argument can exclude an infinite orbit.

The [[theory/g1_tower/L3608_toll_record_dictionary/evidence/_index|shared exact
evidence]] checks the shifted indices on the deep integer fixture and a
scalar example with genuine descent. The asymptotic statement rests on the
written proof, not on those finite tests.

## Roadmap

The identities and necessary bound are closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing|arithmetic
upper bound on the same signed remainder]] remains open.
