---
name: theory/g1_tower/L3678_proportional_gap_index_certificate
desc: A source ideal and pure-constant syzygies bound the complete projected image
  index, including bounded dyadic excess.
tags: []
sources: []
id: L3678
statement: Under L3667's definitions (odd a>=3, eta=+/-1, h>=1, ell=2, m=4h+4, t^20=2,
  the projection pi, d, D, K and the descent lattice S_h), let (A_j,C_j) be the source
  pair of U=v^j, j=0,1,2, let I_h be the image of S_h under U -> (D pi(A_U),-D pi(C_U)),
  and put K_h=K, alpha0=h(2h+1), e=alpha0+28h+60, sA=2^d/a^alpha0, A_jprime=sA A_j, k_h=[Z[t]:(A_0prime,A_1prime,A_2prime)],
  and N_h=gcd_{j<k,0<=f<20} D sA pi(t^f(A_j C_k-A_k C_j)). Then all gcd entries are
  integers, N_h>0, J_h=det(I_h) divides a^e k_h N_h, v2(k_h)=delta_h=20d-(234h^2+804h+78)
  in [0,19], gcd(k_h,a)=1, K_h<=v2(N_h)<=K_h+4, and K_h<=v2(J_h)<=K_h+23. Writing
  alpha=log2(a), log2(N_h)<=(299/20+9alpha/2)h^2+O_a(h), hence log2(J_h)<=(299/20+13alpha/2)h^2+log2(k_h)+O_a(h).
status: proved
tier: 0
depends_on:
- L3663
- L3664
- L3667
created: '2026-10-27T21:40:00Z'
updated: 2026-10-31T21:28:12Z
---

# theory/g1_tower/L3678_proportional_gap_index_certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3678_proportional_gap_index_certificate/_proof|_proof]]: A source ideal and pure-constant syzygies bound the complete projected image index, including bounded dyadic excess. Proof and exact scope.

***

**Standing and verification.** Author-recorded, tier 0. The
[proof](_proof.md) establishes exactly the displayed statement, with its
external premises and limitations. No independent review or Lean proof
is claimed. The fixed proportional-gap tape exclusion remains open.

**Dependency roles.** [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 supplies the integral canonical source, descent equations and common dyadic precision]]; [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664 supplies the three independent field sources and their nonzero syzygy outputs]]; [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663 supplies the uniquely least dyadic and multiplier terms of the sources, which fix the dyadic and multiplier parts of k_h]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-index and projective-image evidence reconstructs the finite checks and exact witnesses]].
Finite checks supplement the proof and do not establish its asymptotic claims.

## Roadmap

[[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_index|The local multiplicity theorem and fixed-base power gcds bound the remaining source ideal]]. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient|Ordinary escape remains a separate obligation]].
