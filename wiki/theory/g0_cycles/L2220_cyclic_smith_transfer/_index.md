---
name: theory/g0_cycles/L2220_cyclic_smith_transfer
desc: "The cyclic affine lattice has one Smith obstruction; an adjacent exponent transfer from an integral source has an exact reduced denominator."
tags: []
sources: []
id: L2220
statement: |
  Let q>=3 be odd, c an integer, and e=(e_0,...,e_(K-1)) a positive
  integer word, K>=1, A=sum e_i, S_j=sum_(i<j)e_i,
  Delta=2^A-q^K and rho_q(e)=sum_(j<K)q^(K-1-j)2^S_j.
  For (C_e x)_i=2^e_i x_(i+1)-q x_i with cyclic indices,
  det(C_e)=(-1)^(K-1)Delta and the Smith form is
  diag(1,...,1,abs(Delta)). The map
  b -> sum_(j<K)q^(K-1-j)2^S_j b_j modulo abs(Delta)
  induces Z^K/C_e Z^K isomorphic to Z/abs(Delta)Z.
  Thus C_e x=c*1 has an integer solution iff Delta divides c*rho_q(e).
  If K>=2 and e' adds one at i and removes one at j, i!=j, e_j>=2,
  its numerator change is q^(K-1-j)2^S_(i+1)rho_q(e_(i+1),...,e_j)
  for i<j, and -q^(K-1-i)2^(S_(j+1)-1)rho_q(e_(j+1),...,e_i)
  for i>j. If the source solution is integral and i,j are cyclically
  adjacent, every target phase has reduced denominator
  abs(Delta)/gcd(abs(Delta),c). No primitiveness is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T10:32:49Z
updated: 2026-10-26T10:32:49Z
---

# theory/g0_cycles/L2220_cyclic_smith_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2220_cyclic_smith_transfer/_proof|_proof]]: Proof of the cyclic Smith quotient, exact two-position transfer identity, and adjacent-transfer denominator formula, with general forcing.

***

The [proof](_proof.md) keeps the multiplier and forcing throughout.
Its divisibility test concerns the full ordinary integer system. It is
not a selected-prime test or a statement about integral differences.

**Standing.** Author-recorded proof, tier 0; no independent review or
formal verification. The argument is elementary and self-contained.
The [shared executable evidence](../../../research/g0_cycles/integral_conductor_systems/evidence/_index.md)
replays exact transfer identities and the specified sign, multiplier and
forcing controls. These finite checks supplement the written proof.

## Roadmap

The statement is complete. For unit forcing and absolute conductor greater
than one, every adjacent unit transfer from an integer source loses
integer closure. Nonadjacent and coupled moves are not excluded.
[[research/g0_cycles/integral_conductor_systems/_index|The full-conductor
sketch]] retains their open selection problem and the failed repairs;
this claim does not prove
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
