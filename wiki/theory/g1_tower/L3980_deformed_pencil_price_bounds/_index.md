---
name: theory/g1_tower/L3980_deformed_pencil_price_bounds
desc: Prime coefficient faces rule out subcritical Gaussian deformations uniformly and bound shifted order-two phase repairs after full primitive division.
tags: []
sources: []
id: L3980
statement: |
  For the complete Thue-Morse source xi of L3969 after prefix 1110,
  put A_k(X)=27X+35+C h_(2k), nu(k)=20k^2+67k+11+epsilon_k,
  b(k)=16k^2+37k, and D_(N,a,lambda)=det(lambda^binom(a+i+j,2)
  A_(a+i+j)(X)), 0<=i,j<N, with a>=1,N>=2. Let P be its full
  primitive integer polynomial. For lambda=q^-u, u a nonzero
  half-integer with u<4, its exact source value is nonzero and
  H-log2||P||_1 < N(-20N^2+303N+89)/36, where H=v2(P(xi)).
  In particular the gain is negative for every a>=1,N>=16,
  independently of all coefficient content coprime to six.
  For every lambda>=1/q both pencil matrices are positive definite,
  so D has only strictly negative real roots. At lambda=q^-4 this
  root guard survives entry factors r^(-gamma epsilon_k), |gamma|<=4.
  At N=2, lambda=q^-4, H=40a^2+214a+236+
  min(epsilon_a+epsilon_(a+2),2epsilon_(a+1)) and the primitive leading
  coefficient has three-valuation 32a^2+132a+99; gain is negative for a>=3.
  With kappa=epsilon_a-2epsilon_(a+1)+epsilon_(a+2) and
  lambda=q^-4 r^-kappa, H=40a^2+224a+264+epsilon_a+epsilon_(a+2)
  and that three-valuation is 32a^2+138a+112-min(kappa,0);
  gain is negative for a>=4. This polynomial equals the primitive
  gamma=1 phase-corrected polynomial at N=2. No cofinal price bound
  for critical or supercritical growing orders, or for arbitrary
  original-image kernels or H1 orbits, is asserted.
status: proved
tier: 0
depends_on: [L3969]
created: 2026-10-28T23:44:50Z
updated: 2026-10-28T23:44:50Z
---

# theory/g1_tower/L3980_deformed_pencil_price_bounds

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3980_deformed_pencil_price_bounds/_proof|_proof]]: Exact prime faces, an elementary positive-pencil guard and coefficient-height lower bounds with all odd content paid.

[[theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/_index|evidence/]]: Rebuild complete primitive deformed pencils, literal source values, finite exceptions and prime-face controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains
every original deposit and the complete coefficient gcd. No independent
verification or general height barrier is claimed.

**Dependency role.**
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete source, coefficients and calibrated word]].
The argument derives its determinant faces and price bounds directly.
The root mechanism extends
[[theory/g1_tower/L3974_complete_source_positive_pencils/_index|the positive-pencil guard of L3974]];
it does not assume a new general method for excluding roots.

The [evidence](evidence/_index.md) rebuilds 108 finite parameter records,
including the positive order-two exceptions and nontrivial odd content.
The infinite bounds come from strict prime-valuation faces, not these
samples. The [research application](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/deformed_pencils.md)
keeps the critical, supercritical and arbitrary-H1 gaps distinct.

## Roadmap

The stated bounds have no open proof step. Cofinal affordable price in
the residual families and the whole L527 supplier remain open.
