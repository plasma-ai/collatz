---
name: theory/g1_tower/L3890_contact_content_split
desc: "Complete contact content splits between the root length and bank-value spacing; exact nonroot selection also retains a shear."
tags: []
sources: []
id: L3890
statement: |
  For n>=2, an odd integer a>=3 and an integral source with
  h_n=det(f_(1+i+j))_(0<=i,j<n) nonzero, let M=(f_(k-l)),
  n<k<2n, 0<=l<=n, L=ker_Z M, and g_min the gcd of its maximal
  minors. Give the image a^n(P(2/a),[Pf]_(<=n)(2/a)) the unique
  weighted coefficient metric, omega_l=2^l*a^(n-l), and let Lambda
  be its complete odd saturation in Z^2. For a kernel basis with
  P1*C2-P2*C1=kappa*q^(2n), |kappa|*g_min=|h_n| and the odd index
  K=odd(h_n)/odd(g_min). Its weighted area is
  sqrt(sum_(i<j)(omega_i*omega_j*m_ij)^2)/
  (2^v2(g_min)*odd(h_n)), where m_ij omits columns i,j.
  At an integer bank Y let G be the raw bank-value gcd and
  u_Y*(1,-Y) the image of the primitive raw root. Then
  |u_Y|G=4^n|kappa|, K=odd(u_Y)*odd(G), the saturated root is
  shortened by odd(u_Y), and its bank-value generator is 2^v2(G).
  Writing rho for the saturated root length, h for the transverse
  spacing and theta for a unit-value representative's root shear,
  nu(Y)^2=min_(k>=1)(k^2*h^2+rho^2*dist(k*theta,Z)^2).
  Odd division can shorten the transverse spacing at actual finite
  orbit cuts; it is not confined to root shortening.
status: proved
tier: 0
depends_on: ["L3350"]
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# theory/g1_tower/L3890_contact_content_split

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3890_contact_content_split/_proof|_proof]]: Complete contact content, weighted area, root and value splitting, and the exact shear formula.

[[theory/g1_tower/L3890_contact_content_split/evidence/_index|evidence/]]: Exact author checks of L3890, with full input scope and control maps.

***

Author-recorded, tier 0. The [proof](_proof.md) establishes the stated
identities and scope. The [executable evidence](evidence/_index.md)
checks the specified finite instances with exact arithmetic. Neither
constitutes independent verification or a solution of L527.

## Roadmap

The full index and shear are determined. A cofinal upper estimate for the nonroot minimum on one actual H1 source remains open.
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/_index|The full-prefix sketch states how this result enters the remaining argument and which bridge is open]].
