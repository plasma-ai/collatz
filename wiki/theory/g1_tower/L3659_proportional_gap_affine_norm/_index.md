---
name: theory/g1_tower/L3659_proportional_gap_affine_norm
desc: Signed-source bounds give the complete affine-tail norm in terms of its actual odd content.
tags: []
sources: []
id: L3659
statement: |
  Use d_i=10+i, g_i=ceil(3(11+i)/10), E_0=0,
  E_(i+1)=E_i+g_i+d_(i+1), D_i=sum_(k<=i)d_k, and
  v_j=sum_(k<20j)(2^g_k-1)2^E_k/a^D_k. For a in {3,5},
  eta in {1,-1}, n>=3, let P_n be the complete primitive integer
  polynomial of H_n(M)=det(M+eta*v_(i+j))_(i,j<n).
  Put Dn=n(n-1)(800n+170)/3 and let G_n be the odd part of the
  gcd of the two integer coefficients of a^Dn H_n.
  Then deg(P_n)=1, gcd(G_n,2a)=1, and
  ||P_n||_1=2^(6n^2-14n+8) a^((200n^3+1740n^2-3110n+1170)/3)
  F_(n-1) theta_n/G_n, with
  (9/10)(99/100)^(n-1)<F_(n-1)<11/10 and 1/2<theta_n<3.
  At L3650's compatible original bank rho,
  v2(P_n(rho))=780n^2-1256n+476.
  If N_m is the odd part of the numerator in lowest terms of
  det(v_(i+j+1)-v_(i+j))_(i,j<m), then
  G_n divides gcd(N_(n-1),N_n)^2.
status: proved
tier: 0
depends_on: [L3650, L3162]
created: 2026-10-27T09:13:00Z
updated: 2026-10-27T09:34:28Z
---

# theory/g1_tower/L3659_proportional_gap_affine_norm

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3659_proportional_gap_affine_norm/_proof|_proof]]: Dominant signed sources, deletion cofactors, complete normalization and a neighboring-gcd upper divisor.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) bounds
the actual forty signed sources, including their overlapping real row
clusters. Both affine coefficients, complete dyadic content and the
actual odd coefficient gcd are included. The exact value calculation
is an application of
[[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162's convex-tail argument]],
whose odd-multiplier proof is restated where needed; it is not a new
value mechanism.

The original bank and its reset coordinates are those of
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]].
The real sums below bound rational coefficients only. They are never
identified with the compatible dyadic bank.
The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|exact evidence]]
reconstructs the source bounds and all reported finite specializations.

## Roadmap

The norm identity is closed at author standing. Its useful surplus
still requires the actual odd content to attain a specified cofinal
rate, described in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_derivatives|the auxiliary-family comparison]].
Neither that rate nor the fixed-tape exclusion is proved.
