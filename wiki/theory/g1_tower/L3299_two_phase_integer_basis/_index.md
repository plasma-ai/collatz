---
name: theory/g1_tower/L3299_two_phase_integer_basis
desc: |
  An explicit full integer basis, exact evaluation image and local cost for a two-phase unit-gap reset source.
tags: []
sources: []
id: L3299
statement: |
  For h,m>=2 let p_0=0, p_j=sum_(i=1..j)(m-1+ceil(i/h)),
  Phi=sum_(j>=0)2^j z^p_j, D=hm, L=2hm and t=(h-1)m.
  Set C=1+(1-z)sum_(j=1..h)2^j z^(jm), E=1-2z^(m+1),
  U=(z^t,z^t(1-2z^m)), V=((C-z^t)/(z-1),(E-z^t(1-2z^m))/(z-1)).
  Then Gamma(D,L)={(A,B) in Z[z]^2: degrees<=D, B Phi-A=O(z^L)}
  equals ZU+ZV, det(U,V)=-2^(h+1)z^L, and both evaluated errors
  at 2/3 have exact dyadic order V_0=L+h+1. The cleared image
  (b,a)=(3^D B(2/3),3^D A(2/3)) equals the congruence lattice
  a=Phi_2(2/3)b mod 2^V_0. For each of U,V the full local cost
  N_D(A)+3^(m-1)N_D(B) is at most 64*3^((h+1)m-1),
  where N_D(P)=sum_j |P_j|2^j 3^(D-j); V has A_D=-2^h.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T12:59:10Z
---

# theory/g1_tower/L3299_two_phase_integer_basis

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3299_two_phase_integer_basis/_proof|_proof]]: An explicit full integer basis, exact evaluation image and local cost for a two-phase unit-gap reset source.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent verification or kernel warrant.

This removes the integer-source index ambiguity at the stated cuts.
Its local margin grows for h>=4 while the initial depth grows with m.
The [prefix filter](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/phase_windows.md) retains the same
source and reduces its original-bank application to an explicit open height
estimate. It does not obtain a cofinal supplier merely from this local bound.

## How to verify

Read the proof and run the [shared finite evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/evidence/_index.md)
from the repository root using its documented command. The finite calculations
check the construction and controls; the infinite statement rests on the proof.

## Roadmap

The stated proposition has a complete author argument. The remaining
[original-prefix height and H1 transfer questions](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/_index.md)
are outside it. No proof of L527 or certified keystone is asserted.
