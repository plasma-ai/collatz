---
name: theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction
desc: "A strict three-carry cross-moment contraction excludes orthogonal affine weak quadratic formats in any finite dimension."
tags: []
sources: []
id: L8301
statement: |
  Let R_0,R_1 be real orthogonal d by d matrices. On triples of d by d
  matrices define A by summing R_b Z_h R_e^T/2 into block k over the six
  (h,k,b,e) edges (0,0,0,0),(0,1,0,1),(1,0,1,1),(1,2,0,0),
  (2,1,1,0),(2,2,1,1). If the spectral radius of A is less than one,
  then for every actual seed s and translations c_0,c_1, the value
  W(n)=floor(log_2 n)+||z(n)||^2, z(1)=s, z(2m+b)=R_b z(m)+c_b,
  fails some native shortcut 3x+1 comparison at n>=3.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T04:03:29Z
---

# theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_proof|_proof]]: Native carry moments and odd-tail drift contradict each other under strict cross-moment contraction.

[[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/evidence/_index|evidence/]]: Exact author evidence with retained inputs; finite checks do not independently certify the written proof.

***

The [proof](_proof.md) combines a native carry chain with a variance
contradiction for the scalar odd drift. Conditional first moments are bounded;
strict cross-moment contraction gives a linear variance lower bound, while
the weak odd-tail bound and fourth moments give a sublinear upper bound.
All averages use actual positive finite numerals.

Standing is author-recorded, tier 0. The [evidence](evidence/_index.md) checks
the carry interface and exact modular observability ranks for two rational
pairs, plus an exact exceptional section in dimension four. The rank test is
sufficient; a failed modular rank test alone is not an exception theorem.

## Roadmap

The conditional exclusion has an author proof. Pairs with a peripheral carry
section are covered by the separate
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|balanced carry-martingale exclusion]],
which does not assume the strict contraction used here.
