---
name: theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/_proof
title: "Subspace descent with a distinguished coordinate"
desc: "Coordinate pivots either retain independent forms or expose a zero subsum containing the source."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Subspace descent with a distinguished coordinate

***

Fix a finite set S of primes, T contained in S, rational coefficients a_i
(0<=i<d), with a_0 nonzero, and delta>0. For nonzero integer coordinates x_i
write H=max |x_i|, L=sum a_i x_i, and

```text
P(x) = product_i core_S(|x_i|)
       * product_(p in T) |L(x)|_p/|x_0|_p.
```

There are only finitely many vectors satisfying P(x)<=H^(-delta) and

```text
sum_(i in J) a_i x_i != 0
for every subset J containing 0.                         (ND0)
```

In particular P>=c H^(-delta) on ND0 for some c>0. Coordinates and
coefficients may have either sign. The constant is not uniform in d, the
forms, the primes or delta. Ordinary integer coordinates are essential:
core_S(|x_i|)>=1 is used when coordinates are discarded.

## Linear algebra lemma

Let V be a rational linear subspace on which each coordinate functional f_i
is nonzero, and put ell=sum a_i f_i. Either:

1. there is a coordinate basis I of V*, containing 0, for which replacing
   f_0 by ell is again a basis; or
2. some J containing 0 satisfies sum_(i in J) a_i f_i=0 identically on V.

Here is an elementary proof, including the basis-exchange point. Choose a
coordinate basis B containing f_0. Make a graph on its basis elements: two
vertices are adjacent if some coordinate f_i has nonzero coefficients at
both vertices. Each coordinate is supported within one graph component;
the spans of the components form a direct sum. Let C be the component of
f_0, and J the indices of coordinates supported on C.

If ell has zero projection onto C, then its expression sum a_i f_i shows
sum_(i in J) a_i f_i=0. This is alternative 2.

Otherwise there is a path from f_0 to a basis vertex where ell has nonzero
coefficient. Choose a shortest such path b_0=f_0,...,b_r. If r=0, the
chosen basis already has the required exchange. If r>0, all earlier path
vertices have zero ell coefficient. A coordinate f_k witnessing the last
edge has nonzero coefficients at b_(r-1) and b_r and no coefficient at any
b_j with j<r-1, since such a coefficient would give a shorter path. Pivot:
replace b_r in B by f_k. The new ell coefficient at b_(r-1) is

```text
- ell_(b_r) * (f_k)_(b_(r-1)) / (f_k)_(b_r),
```

which is nonzero. The witnesses for earlier edges have zero b_r coefficient
(otherwise there was a shorter path to b_r), so those edges survive this
pivot. The pivot did not remove f_0. Thus the new basis has a path to a
nonzero ell coefficient of length at most r-1. Iterating proves alternative
1. All pivots use coordinate functionals. This proves the lemma without
assuming the original coordinates are independent on V.

## Subspace descent

Prove finiteness on every rational V by induction on r=dim V. A V on which
some coordinate is identically zero has no eligible vectors. If the second
alternative of the lemma holds, V has no ND0 vectors. Otherwise choose I
from the first alternative. The selected coordinates y=(x_i)_(i in I) are
integers and give an injective rational linear parametrization of V.

At infinity and primes in S outside T use their coordinate forms. At each
p in T use ell and the coordinate forms indexed by I without 0. These are
independent by the lemma. Their exact form product is

```text
P_I(y) = P(x) / product_(i not in I) core_S(|x_i|) <= P(x).
```

Also ||y||<=H. Thus P(x)<=H^(-delta) implies
P_I(y)<=||y||^(-delta). If r>=2, the imported theorem puts these y into
finitely many proper rational subspaces. Their preimages in V have lower
dimension, so apply induction on each one. The forms, I and the subspaces
are fixed at each stage; there are finitely many branches and at most d
stages. No claim about effective constants is involved.

For r=1, ell=beta f_0 with nonzero beta. The selected product is
core_S(|x_0|) times product_(p in T)|beta|_p, bounded below by a fixed
positive constant. The small-product inequality bounds H; bounded integer
vectors are finite. The r=0 case has no nonzero-coordinate vectors.

This proves the assertion. The lower-bound formulation follows by applying
finiteness at the requested exponent and decreasing c to cover its finite
exceptions. ND0 implies L!=0, so all these products are positive.

## Scope and a necessary exception

The positive-sum theorem is the case a_i>=0, x_i>0, a_0>0, when ND0 is
automatic. The one-minus consequence also follows whenever the total
magnitude of negative terms is less than a_0 x_0>0.

The condition cannot be removed. With S={2,3}, T={2}, a=(1,-1,1), and
x=(1,1,2^h), the product is 2^(-h), H=2^h, and the subset {0,1} sums to
zero. Such an artificial vector is not asserted to be an orbit vector.


The imported theorem is the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]], printed page 741 of Corvaja–Zannier (2005). Only its stated fixed-form confinement is used.
