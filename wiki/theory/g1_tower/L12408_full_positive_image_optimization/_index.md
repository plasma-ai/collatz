---
name: theory/g1_tower/L12408_full_positive_image_optimization
desc: Odd saturation and a complete positive lattice minimum give the exact fully normalized original-image optimum at every raw-tail endpoint.
tags: []
sources: []
id: L12408
statement: |
  Let F=sum c_k z^k be an integral series with infinitely many nonzero
   coefficients, w=2/3, and 0<=n<=N. Let K(n,N) contain all integral
   (Q,R) with deg Q<=n, deg R<n and QF-R=0 mod z^N.
   Put kappa(u)=min_(k>=u,c_k!=0)(k+v2(c_k)), alpha_j=j+kappa(N-j),
   K_t={U in K: 2^max(0,t-alpha_j) divides q_j for every j}, and
   P_t=I_n(K_t), where I_n(Q,R)=3^n(Q(w),R(w)). For an integer
   lattice P put P^odd={v in Z^2:hv in P for some positive odd h},
   and H_+(P^odd)=min{a+b:(a,b) in P^odd,a,b>=0,a+b>0}, with
   value infinity if empty. For every integer t, the maximum over
   nonnegative nonzero (A,B) in P_t of
   t-v2(gcd(A,B))-log2((A+B)/gcd(A,B)) is exactly
   t-log2 H_+(P_t^odd), with empty maximum minus infinity.
   The same equality holds with positive-integer bit_length in place
   of log2. Nonempty maxima are attained and have exact integral lifts.
   If K is nonzero, let alpha_min,alpha_max range over its active Q
   coefficients. The supremum over all positive original images of
   T_N(Q)-v2(gcd(A,B))-log2((A+B)/gcd(A,B)), where
   T_N(Q)=min_(q_j!=0)(v2(q_j)+alpha_j), is the finite maximum of
   t-log2 H_+(P_t^odd) for alpha_min<=t<=alpha_max. The analogous
   bit_length formula holds. For t>=alpha_max, K_(t+1)=2K_t.
   A rank-two HNF image has an explicit odd-saturated HNF and an exact
   positive minimum computable by signed Euclidean floor sums.
   This optimum concerns the unrefined raw-tail certificate, not every
   residual refinement or a complete weighted contact norm.
status: proved
tier: 0
depends_on: [L12407]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T11:37:48Z
---

# theory/g1_tower/L12408_full_positive_image_optimization

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12408_full_positive_image_optimization/_proof|_proof]]: Odd saturation and a complete positive lattice minimum give the exact fully normalized original-image optimum at every raw-tail endpoint.

***

Author-recorded proof, tier 0. No independent review or formal verification is asserted. The complete argument is in [_proof.md](_proof.md).

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the arithmetic exclusion of parity schedules]].

**Dependency roles.** [[theory/g1_tower/L12407_positive_literal_image_certificate/_index|L12407 supplies the literal-tail interpretation and fixed-integer consumer]]; the exact lattice optimization is proved here.

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/_index|whole-source argument]] explains how this result is used and identifies the unproved actual-H1 supplier. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/evidence/_index|shared executable evidence]] states its exact finite domain and reconstructs the original lifts from deterministic inputs. Finite checks confer no independent tier.

## How to verify

Read the statement and proof, then run the shared evidence command from its evidence page. The proof, rather than a success log, warrants the general conclusion. The finite arithmetic and every normalization are checked with explicit failure paths.

## Roadmap

The stated result is complete at author scope. A cofinal original-source supplier for arbitrary actual H1 remains open in the linked argument.
