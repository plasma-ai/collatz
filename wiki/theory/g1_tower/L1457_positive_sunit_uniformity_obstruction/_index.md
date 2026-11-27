---
name: theory/g1_tower/L1457_positive_sunit_uniformity_obstruction
desc: |
  Positive {2,3}-integer sums with o(N) terms can total 2^N. Thus a general
  linear term-count error in the fixed-term inequality is impossible.
tags: []
sources: []
id: L1457
statement: |
  For every positive integer N write 2^N-1 by greedily subtracting the largest
  integer 2^a 3^b not exceeding the remainder, with a,b>=0. Its number k_N
  of summands satisfies k_N=o(N). After adding the summand 1 the coordinates
  are positive {2,3}-integers, their sum is 2^N, their maximum 2-adic norm
  is 1, and their maximum ordinary norm is at most 2^N. For any fixed
  0<epsilon<1, an inequality v2(sum x_i)<=epsilon*log2(max x_i)+c(k,epsilon)
  on all such k+1 coordinates must therefore have
  c(k_N,epsilon)>=(1-epsilon)N; no c(k,epsilon)=O(k) works on this domain.
  The examples are not asserted to satisfy the joint reset clock and toll
  identities of an actual positive-integer orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:13:46Z
---

# theory/g1_tower/L1457_positive_sunit_uniformity_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_proof|_proof]]: Proof of L1457: Positive {2,3}-integer sums with o(N) terms can total 2^N. Thus a general
linear term-count error in the fixed-term inequality is impossible.

[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/evidence/_index|evidence/]]: Exact greedy smooth sums through exponent 4096, endpoint-counterword
parameters, and the actual (9,3,4) nonunit-relation control.

***

**Standing.** Proved, tier 0: author-recorded. The [proof](_proof.md) is a
constructive asymptotic argument; the [evidence](evidence/_index.md) retains
exact finite decompositions through N=4096 and two related scope controls.

The [[theory/g1_tower/_index|G1 area]] supplies the target context. This
obstruction applies to the unrestricted positive-sum domain. It does not
refute the actual-chain hypothesis of
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453, whose sufficient
uniformity statement must exploit the reset clock and tolls]].

## Roadmap

The stated unrestricted obstruction is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|growing-cluster
argument]] records the surviving clock-restricted question and the exact
additional structure that these counterexamples need not satisfy.
