---
name: theory/g0_cycles/L12665_native_joint_pair_selector
desc: "A primitive 15601-row native source defeats the complete fixed pair family combining size, a literal row and residue."
tags: []
sources: []
id: L12665
statement: |
  For every primitive binary word e containing both letters with
  K=length(e), A=sum(e), D=2^A-3^K>0, let rho(e) be its affine content,
  G=gcd(rho(e),D), c=D/G, and let X be its positive native 3x+c cycle.
  At each one cut j let t_j count following twos and
  u_j=(X_j-c)/(2*3^t_(j-1)). There are unequal u_i,u_j such that, with
  d=strip_6(u_i-u_j) and r the least positive residue of d*c^(-1) modulo
  48, at least one holds: d<c; or c<d<9c and v2(3d+c)=2; or d<r*c.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12665_native_joint_pair_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12665_native_joint_pair_selector/_refutation|_refutation]]: A primitive 15601-row native source defeats the complete fixed pair family combining size, a literal row and residue. Argument and exact scope.

***

The native universal statement is refuted at author tier 0. Its
ordinary-source restriction is not refuted. **Conventions.**
rho(e)=sum_i 3^(K-1-i)2^(sum_{h<i}e_h); strip_6 removes all factors
of two and three. Native c is coprime to six, so the residue is defined.

The [_refutation.md](_refutation.md) records the argument. The
[[research/g0_cycles/normalized_quotient_coupling/evidence/_index|shared evidence account]] states the exact finite
checks and their limitations. The analytic proofs do not depend on a census.

## Roadmap

The fixed native pair family fails. A tested balanced triple repairs
this witness, but uniform ordinary selection remains open in the
[[research/g0_cycles/normalized_quotient_coupling/_index|coupling sketch]].
