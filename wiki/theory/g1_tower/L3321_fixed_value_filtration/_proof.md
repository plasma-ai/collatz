---
name: theory/g1_tower/L3321_fixed_value_filtration/_proof
desc: |
  Exact HNF filtration and a shortest-vector argument characterize
  positive-price escape without confusing a formal series with its value.
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T08:00:00Z
---

# theory/g1_tower/L3321_fixed_value_filtration/_proof

***

## Canonical filtration

Odd saturation means Z^2/E is a finite two-group. Its row HNF therefore
has the form in [L3321](_index.md). Write
u=2^a0 x and v=rx+2^b y. If W>=b, the congruence
v-alpha u=0 modulo 2^W forces
(r-2^a0 alpha)x=0 modulo 2^b. Equivalently,
x is divisible by 2^max(0,b-d). Thus u is divisible by 2^a.
If W>=a as well, v is divisible by 2^a. This proves containment in
2^a Lambda_(W-a)(alpha).

Conversely let u=2^a s, v=2^a t, with t-alpha s divisible by
2^(W-a). Put x=2^(a-a0)s. Then (r-2^a0 alpha)x is divisible by
2^b, and v-alpha u is divisible by 2^W, hence by 2^b.
Subtracting shows v-rx is divisible by 2^b, so (u,v) belongs to E.
Both inclusions are exact. The scale costs a bits of precision and
a bits of ordinary price, not a free precision gain.

## Positive-price escape

Write Lambda_T for the determinant-2^T lattice in the statement.
It always contains (2^T,0), so P_T exists. If alpha=-a/b<0 in
lowest terms with b>0, dyadic integrality forces b odd. For s>0,t>=0,
the positive integer as+bt is divisible by 2^T. Consequently

$$
2^T\le as+bt\le\max(a,b)(s+t),
$$

and 2^T/P_T is bounded. If alpha=a/b>=0 in lowest terms, the fixed
ray (b,a) belongs to every Lambda_T and supplies escape, including
alpha=0.

Suppose alpha is irrational. The nested lattices Lambda_T have shortest
nonzero Euclidean length lambda_T tending to infinity. Otherwise some
bounded nonzero integer pair would occur for arbitrarily large T, hence
in their intersection. It would satisfy t=alpha s in Z_2; s=0 forces
t=0, and s!=0 would make alpha rational.

Choose a shortest primitive lattice vector b_1 and extend it to an
integral lattice basis. Reduce the second vector b_2 along b_1 so its
parallel component has magnitude at most lambda_T/2. Its perpendicular
component has magnitude 2^T/lambda_T. Since b_1 is shortest,

$$
\lambda_T^2\le \frac{2\,2^T}{\sqrt3}.
$$

The triangle inequality and equivalence of the two planar norms give
||b_1||_1+||b_2||_1<=C 2^T/lambda_T for an absolute constant C.
The positive-box lemma of
[[theory/g1_tower/L3320_priced_source_images/_index|L3320]]
then supplies a strictly positive point at no larger price. Therefore
2^T/P_T>=lambda_T/C tends to infinity.

## Consequence and limitation

Any fixed full-rank odd-saturated evaluated source image has the stated
canonical form after a finite threshold. Its positive-price question
therefore reduces to the bare value alpha up to a fixed scale. For a
compatible ordinary bank, alpha=-Y is precisely the negative rational
case. Formal nonrationality, formal contact and rank do not change that
fact. A successful source argument must exclude compatibility by further
arithmetic information about its coefficients and support.

**Verification.** Author proof; no independent review. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/evidence/_index|finite image and control checks]]
test both inclusions on exact images and preserve the negative rational
ceilings. They are illustrative checks, not the infinite proof.
