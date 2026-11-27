---
name: theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index
title: "Filtered boundary obstructions and the actual origin index"
desc: "Two filtered lifting maps determine boundary rank, and surplus degree bounds the nonunit origin index without bounding integral lift height."
tags: []
sources: []
id: L9950
statement: |
  For n>=2 and an infinite binary word epsilon, let T_(i,k)(Y)=Y^Phi(i-k), i=1,...,n, k=0,...,2n, where Phi(h)=h(h-1)/2+C_(8n+h)-C_(8n) and C_j=sum_(a<j)epsilon_a. Set r=n+1, b=max{h:Phi(h)=0}, J={1-b,...,n-b}, and let C_D be the coefficient matrix of T R=0 for degree-at-most-D vectors. The block T(0)[:,J] is upper triangular with determinant one. Put M_D=ker_Z C_D, k_D=rank M_D, U_D=ker_(F_p[Y])(T mod p) in degrees <=D, S_D=image(M_D/p M_D) in U_D, and F_D=U_D/S_D. For every prime p and D>=0, with all degree-minus-one spaces zero, let y_D and i_D from F_(D-1) to F_D be induced by multiplication by Y and ordinary inclusion. The ranks over F_p of the actual constant and degree-D coefficient images of M_D are respectively k_D-k_(D-1)-dim ker y_D and k_D-k_(D-1)-dim ker i_D. If d_* is the largest rational minimal kernel degree, D>=d_*, s=D-d_*+1, a_D=rank_Q C_D, mu_D is the Euclidean coefficient covolume of M_D, and I_D is the index in Z^r of its free-constant image on J^c, then I_D^s<=mu_D<=(2n+1)^(a_D/2). Independent constant vectors modulo two, or independent own-degree leading vectors modulo three, of any integral polynomial family imply independent evaluations at 8/9. These statements provide no bound on the heights of integral polynomial lifts.
status: proved
tier: 0
depends_on: ["L4476"]
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:29:40Z
---

# Filtered boundary obstructions and the actual origin index

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_proof|_proof]]: Exact sequences identify the missing modular lifts; contracting quotient maps charge their true image index.

***

The [proof](_proof.md) separates three costs: rational degree, a nonunit
boundary image, and the height of its integral representatives. Only the
first two enter the displayed index inequality.

**Dependency role.** [[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 supplies the reduced polynomial kernel basis and its predictable-degree formula]].

**Current verification record.** Author-recorded proof, tier 0. No independent
review or cofinal small-lift theorem is claimed. Read the proof; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/_index|the exact finite evidence and its rerun command]]
checks the finite lifting obstructions and the boundary certificates.

## Roadmap

The stated formulas are proved at author standing. Bounding the height of
actual lifts remains open; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/_index|the integral-selection sketch states the cofinal gap and coverage limits]].
