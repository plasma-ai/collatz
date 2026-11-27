---
name: theory/g1_tower/L1456_carry_elimination_height_cost
desc: |
  Bank elimination and complete carry elimination on proportional linear-ramp
  windows require logarithmic coefficient costs linear in selected depth.
tags: []
sources: []
id: L1456
statement: |
  On a g=1 reset ramp d_j=d_0+j with d_0>=1 an integer, consider k>=1
  resets starting at i>=0, with bank
  coordinate x_0=3^D m_i and the k positive carry coordinates x_1,...,x_k
  defined in the proof. Set rho=2(2/3)^d_(i+1)<1. Every integral relation
  sum_(l=0..k)a_l x_l=0 with a_0!=0 has height H=max_l|a_l| at least
  (1-rho)3^d_i m_i. For k=i tending to infinity through positive-integer
  realizers of finite ramp prefixes, and F=sum_(a=i+1..2i)d_a,
  liminf log2(H)/F >= (log2(3)-1)/3. Any k-1 independent integral relations
  among the carry coordinates alone have cumulative logarithmic sup-norm
  height at least log2(max_l x_l)-(k-1)log2(k)/2, which is
  (log2(3)-o(1))F when k=i. Their positive sum E is coprime to 6 and
  log2(E)>=log2(3)sum_(a=i+1..i+k-1)d_a. No infinite integer realizer or
  failure of the actual-chain uniformity hypothesis is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:13:46Z
---

# theory/g1_tower/L1456_carry_elimination_height_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1456_carry_elimination_height_cost/_proof|_proof]]: Proof of L1456: Bank elimination and complete carry elimination on proportional linear-ramp
windows require logarithmic coefficient costs linear in selected depth.

***

**Standing.** Proved, tier 0: author-recorded. The [proof](_proof.md) uses
positivity, a primitive cofactor vector and Hadamard's inequality. The
finite coordinate identities are checked in
[[theory/g1_tower/L1455_growing_carry_image_index/evidence/_index|the shared
exact carry evidence]], with its range and limitation stated there.

The [[theory/g1_tower/_index|G1 area]] supplies the target context. These
lower bounds rule out ordinary sublinear coefficient-height suppliers on
the specified windows. They do not identify ordinary height with the
arithmetic loss in a source theorem, nor refute a different window scale.

## Roadmap

The stated height obstruction is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|growing-cluster
argument]] leaves cancellation or amortization of the actual S-adic losses
open. A weighted norm that distinguishes an admissible integer zero remains
a separate possible input.
