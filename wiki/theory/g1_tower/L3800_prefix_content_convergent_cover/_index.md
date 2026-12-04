---
name: theory/g1_tower/L3800_prefix_content_convergent_cover
desc: Every sufficiently cheap full-content prefix center in the main valuation case comes from an explicit power-ratio convergent.
tags: []
sources: []
id: L3800
statement: |
  Let 2^K_i m_(i+1)=3^D_i m_i+C_i be a finite positive integer path
  with positive integer exponents and banks and tolls prime to six. Let M=m_0,
  N_t=sum_(i<t)K_i, S_t=sum_(i<t)D_i and U_t=2^N_t m_t/3^S_t.
  Fix e<j, L=N_j-N_e, T=S_j-S_e, q0=U_e-M, and a reduced
  q=u/d with m_j+q>0. Use the primitive residual pair P,Q and full
  price W of L3798. Suppose the outside common content is m_e and
  write d=2^s 3^z r, beta=m_j d+u=m_e 3^w b, w=v3(beta),
  gcd(r,6)=1, z,w>=0, zw=0, 0<=s<L and T+z-w>0.
  Then P=3^(T+z-w)r, Q=2^(L-s)b-3^(T+z-w)r is prime to six,
  and W=(M+1)H(U_e-M)H(q)abs(Q).
  If W<2^(N_j-1), then r abs(Q)<2^(L-s-1)/(m_e 3^z),
  so b/r is a continued-fraction convergent of 3^(T+z-w)/2^(L-s).
  All such centers at a fixed endpoint are covered by finitely many
  prefix cuts, s<L, w<T when z=0, and z>0,w=0 satisfying
  (M+1)H(U_e-M)3^z<2^(N_j-1). No bound on the denominator's
  outside part r is assumed. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3798]
created: 2026-10-28T11:07:20Z
updated: 2026-12-04T02:12:50Z
---

# theory/g1_tower/L3800_prefix_content_convergent_cover

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3800_prefix_content_convergent_cover/_proof|_proof]]: Every sufficiently cheap full-content prefix center in the main valuation case comes from an explicit power-ratio convergent.

***

The [proof](_proof.md) gives the exact finite algebra and the stated
scope. This is an author-recorded result, tier 0; no independent review,
formal verification, or solution of L527 is claimed.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/_index|endpoint-direction approach]] explains its role in
the open cofinal upper-charge construction. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|portable finite evidence]] checks the displayed
identities and controls; its finite domains do not prove an infinite-path
exclusion.

**Dependency role.** [[theory/g1_tower/L3798_two_boundary_primitive_price/_index|L3798 supplies the primitive pair, common-content formula and paid boundary conventions]].

## Roadmap

The stated result is closed at author standing. The cofinal supplier and the arbitrary-length fixed-bank cycle obligation remain open; neither follows by passing to a growing dimension in a fixed-dimensional constant.
