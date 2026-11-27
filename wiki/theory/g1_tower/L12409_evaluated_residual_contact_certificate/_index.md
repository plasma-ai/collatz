---
name: theory/g1_tower/L12409_evaluated_residual_contact_certificate
desc: Complete evaluated residuals give exact image congruence certificates, with an ordinary integral-quotient boundary identity.
tags: []
sources: []
id: L12409
statement: |
  Let F in Z⟦z⟧, w=2/3, C=-F(w) in Z_2, and 0<=n<N.
   Let K(n,N) be the full integer contacts deg Q<=n, deg R<n,
   QF-R=0 mod z^N. For L>=N and integer t>=1 set (coeff_k denotes the z^k coefficient)
   e_k=coeff_k(QF-R), S_L(U)=sum_(N<=k<L)e_k w^k and
   T_L(Q)=min_(q_j!=0)(v2(q_j)+j+kappa(L-j)), where
   kappa(u)=min_(k>=u,c_k!=0)(k+v2(c_k)); use infinity for an
   empty tail. Then K_(t,L)={U in K:T_L(Q)>=t,S_L(U)=0 mod2^t}
   is a complete integer congruence preimage and every member satisfies
   v2(I_n(U)(C))>=t, I_n(U)=3^n(Q(w),R(w)). If L>=t then
   K_(t,L)={U in K:I_n(U)(C_L)=0 mod2^t},
   C_L=-F_<L(w) mod2^t. Its fully normalized positive-image
   optimum is t-log2 H_+(I_n(K_(t,L))^odd).
   If C is an ordinary integer, G=(C+F)/(2-3z) belongs to Z⟦z⟧.
   For U in K put b=[QG]_(N-1), S=[QG]_<N. Then
   (2-3z)S-(CQ+R)=-3bz^N and
   I_n(U)(C)=2^N 3^(n-N+1)b; in particular 3^(N-n-1) divides b.
   If C>0 and F has nonnegative coefficients then all coefficients
   of G are positive. These statements assert no actual-H1 height bound.
status: proved
tier: 0
depends_on: [L12408]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T11:37:48Z
---

# theory/g1_tower/L12409_evaluated_residual_contact_certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12409_evaluated_residual_contact_certificate/_proof|_proof]]: Complete evaluated residuals give exact image congruence certificates, with an ordinary integral-quotient boundary identity.

***

Author-recorded proof, tier 0. No independent review or formal verification is asserted. The complete argument is in [_proof.md](_proof.md).

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the arithmetic exclusion of parity schedules]].

**Dependency roles.** [[theory/g1_tower/L12408_full_positive_image_optimization/_index|L12408 supplies the exact fully normalized optimum for the complete image lattice]].

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/_index|whole-source argument]] explains how this result is used and identifies the unproved actual-H1 supplier. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/evidence/_index|shared executable evidence]] states its exact finite domain and reconstructs the original lifts from deterministic inputs. Finite checks confer no independent tier.

## How to verify

Read the statement and proof, then run the shared evidence command from its evidence page. The proof, rather than a success log, warrants the general conclusion. The finite arithmetic and every normalization are checked with explicit failure paths.

## Roadmap

The stated result is complete at author scope. A cofinal original-source supplier for arbitrary actual H1 remains open in the linked argument.
