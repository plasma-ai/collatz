---
name: theory/g1_tower/L3799_primitive_direction_transport
desc: Exact primitive transport and integer toll removals retain the accumulated binary denominator price.
tags: []
sources: []
id: L3799
statement: |
  Let a positive integer path have positive integer exponents D_i,K_i and
  positive banks and tolls prime to six, with
  2^K_i m_(i+1)=3^D_i m_i+C_i. Put M=m_0, N_j=sum_(i<j)K_i and
  S_j=sum_(i<j)D_i. For a reduced rational q=u/d with beta=m_i d+u>0,
  exact transport q'=(3^D_i q-C_i)/2^K_i has unreduced gcd
  2^min(K_i,v2(beta))*3^min(D_i,v3(d)). For a complete block i<j,
  L=N_j-N_i and T=S_j-S_i, its endpoint denominator is exactly
  2^L d/[2^min(L,v2(beta))*3^min(T,v3(d))]. Outside parts of the
  denominator and shifted-bank numerator are separately conserved.
  For the primitive pair and W of L3798, fixed positive
  rho=2^N_j(m_j+q_j)/(3^S_j(M+q0)) !=1 implies
  W>=2^(N_j-v2(rho))out(Q); exact transport preserves this pair.
  If a direction is born with q_i=0 then W_j>=2^(N_j-N_i)W_i.
  Also, if 0<C_i<2^K_i, q_0=0 and
  2^K_i q_(i+1)=3^D_i q_i-alpha_i with integer 0<=alpha_i<=C_i,
  then after the first a with alpha_a>0,
  den(q_j)=2^(N_j-N_a-v2(alpha_a)) for every j>a.
  Thus one fixed nontrivial integer-removal history cannot give
  W<=2^((1-delta)N_j) cofinally for any fixed delta>0 and N_j tending
  to infinity, at nonzero residual endpoints. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3798]
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:07:20Z
---

# theory/g1_tower/L3799_primitive_direction_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3799_primitive_direction_transport/_proof|_proof]]: Exact primitive transport and integer toll removals retain the accumulated binary denominator price.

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
