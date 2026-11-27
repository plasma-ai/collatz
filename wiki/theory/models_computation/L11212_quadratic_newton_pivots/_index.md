---
name: theory/models_computation/L11212_quadratic_newton_pivots
title: "Exact Newton pivots for the complete quadratic source"
desc: "Every free Cramer direction has an exact source valuation, giving a sufficient odd-count nonvanishing test after full specialization."
tags: []
sources: []
id: L11212
statement: |
  Use the complete source of L11178 for any fixed binary tape epsilon,
  E_k=sum_(i<=k)epsilon_i, and C(k)=k(k-1)/2. Let n>=1, d>=n+1,
  J>=0, A_(t,j)=q0^(tj)h_(J+t+j), 0<=t<n, 0<=j<=d. For m in
  [n,d], let e^(m) be the rational kernel vector supported on
  {0,...,n-1,m}, with e_m=1. Put
  nu=10[C(J+n)+C(n)]+38(J+2n)+E_(J+n)+n*epsilon_(J+n),
  kappa_m=38(m-n)+E_(J+m)-E_(J+n).
  Then for i<n,
  v2(e^(m)_i)=10*C(n-i)+38(m-i)+E_(J+m)-E_(J+n-1)
               +(n-1-i)*epsilon_(J+n),
  and v2(Lambda(e^(m)))=nu+kappa_m. In particular e^(m) is 2-integral.
  For any nonzero rational kernel vector lambda, set
  phi=min_(m=n..d)[v2(lambda_m)+kappa_m], omitting zero coordinates.
  Then v2(Lambda(lambda))>=nu+phi, with equality and nonzero value
  if an odd number of indices attain the minimum.
  For an integral polynomial tuple P in L11207 with nonzero specialization,
  the same sufficient odd-count test is the minimum of
  v2(P_m(q0))+E_(J+m), m=n,...,d, with v2(0)=infinity.
  If epsilon_(J+n+1)=1 and P_n(0) is odd, that minimum is unique at n.
  No nonempty degree-capped character class or uniform height is asserted.
status: proved
tier: 0
depends_on: [L11178, L11207]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T01:15:37Z
---

# Exact Newton pivots for the complete quadratic source

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11212_quadratic_newton_pivots/_proof|_proof]]: Every free Cramer direction has an exact source valuation, giving a sufficient odd-count nonvanishing test after full specialization.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete original source identity and rational kernel]]
and [[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|the fully cleared polynomial specialization]].

The binary test is sufficient, not necessary. Primitive lambda_n odd
implies it. Its converse fails for individual vectors, for example a
cleared e^(m) with m>n, but this does not prove strictness of existential
height bounds. In particular an empty odd-constant class cannot be
treated as an index-two coset.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part newton_pivots
```

This checks 700 complete-source pivots and 2100 low-coordinate valuations.
The statement for all binary tapes rests on the determinant proof.

## Roadmap

The valuation identities are complete. The
[[theory/models_computation/L11213_newton_useful_selection/_index|uniform useful coefficient representative]]
and [[research/models_computation/source_arithmetic_tools/mahler/polynomial_pivots|native source transfers]]
remain open.
