---
name: research/models_computation/source_arithmetic_tools/mahler/construction
title: "A full-source odd-coset construction"
desc: "The exact conductor reduces fully paid exclusion of a quadratic source to a uniform weighted inhomogeneous height bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T22:36:21Z
---

# A full-source odd-coset construction

***

Use the complete binary source in
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178]],
with xi=-(35+cS)/27, c=2^11/3^7. The sought contradiction fixes
xi=M for one positive ordinary integer M. Then S=-(27M+35)/c
is the same rational number in every tail. This is where integrality
and the unchanged source enter; no selected finite realizers are spliced.

## End-to-end sketch

1. Form the saturated integer cancellation kernel Gamma for n complete
   tail rows and d+1 coefficients, retaining all head terms and the
   original affine conversion. This construction is exact.
2. The odd coset lambda_n odd is nonempty, and every one of its vectors
   has v2(Lambda)=nu, hence Lambda nonzero. This is proved in L11178.
3. **Gap:** obtain an odd-coset vector with logarithmic weighted height
   at most (H+delta)n^2+O(n), uniformly in the relevant tapes,
   for some delta<G_odd. This is
   [[theory/models_computation/L11182_quadratic_odd_coset_height/_index|L11182]].
   Alternatively, a nonzero value at the fixed positive source suffices.
   [[theory/models_computation/L11183_common_root_height_contraction/_index|Common-root contraction]]
   supplies a nonzero coefficient pair at the first-minimum bound.
   The [[theory/models_computation/L11187_quadratic_vertical_line/_index|vertical-line bound]]
   further supplies U nonzero for shortest vectors when n is sufficiently
   large. The [[theory/models_computation/L11188_positive_source_real_slab/_index|real-slab bound]]
   gives a source-independent sufficient condition for a useful value:
   |U|>(d+1)c B_(J+n)||W lambda||/62. An affordable vector satisfying
   this stronger inequality has not been supplied uniformly.
   Its value is the separate
   [[research/models_computation/source_arithmetic_tools/mahler/contact|contact, positive-cone or slab-escape gap]].
   A further sufficient condition is strict first-minimum separation
   from the [[theory/models_computation/L11192_ternary_integer_zero_container/_index|ternary container of all integer zero forms]].
   This condition has [[theory/models_computation/L11193_finite_ternary_separation/_index|sixteen exact finite certificates]],
   but its uniform bound remains open. The
   [[research/models_computation/source_arithmetic_tools/mahler/quadratic_lifts|partial recurrence-image and nonlinear-pencil tests]]
   retain the full original prices and do not close that gap.
4. Clear the full original pair (27U,35U+cV), divide its individual
   gcd, and pay for M. The calculation below gives a contradiction
   for large n if step 3 holds.
5. **Gap:** acquire this family, or a proved substitute with its own
   constants, along the actual native itinerary. No transfer to the
   [[research/models_computation/source_arithmetic_tools/mahler/applications|other application rows]]
   is supplied by steps 1-4.

## The paid margin

Write h=8log_2(3), v=10, w=h-v. For d=cn+O(1), J=beta*n+O(1),
[[theory/models_computation/L11179_rectangular_weighted_height/_index|the first-minimum bound]]
has coefficient

```text
H(c,beta)=h*(c/2-1/3)/(c-1)
          +w*((c^2+c+1)/6+beta*(c+1)/2).
```

The exact original form is Z=27UM+35U+cV=-c*Lambda. Its real size
is at most C(M+1)(d+1)max_j|mu_j|, since the real heads are
uniformly bounded. Its pair's odd denominator divides 3^D3, with
D3=8C(J)+O(J+d+1). Its binary denominator is also cleared, but
adds equally to valuation and logarithmic size. If the cleared pair
has content g, dividing it changes this difference by
log_2(g)-v2(g)>=0. Thus no primitive content is borrowed as credit.

For an odd vector, the conductor gives the resulting lower bound on
the valuation-minus-log-size margin:

```text
(G_odd(c,beta)-delta)n^2-O(n+log(M+1)),
G_odd=G+5,
G=v*(beta+1)^2/2-h*beta^2/2-H(c,beta).
```

The additional 5 comes from 10C(n) in the exact conductor, not
from content. At c=5/3, beta=12/5,

```text
G=(266960-167128log_2(3))/2700 > 6466/11475 > 0,
G_odd > 5+6466/11475.
```

The strict rational lower bound follows from 3^17<2^27. Step 3
would therefore yield a primitive nonzero aM+b with
v2(aM+b)>=K and |aM+b|<2^K for large n, impossible for an integer.
For a fixed rational M, its denominator is another fixed cost, so
the universal binary-tape version would exclude all rational originals
of this family. This is stronger scope than a positive native consumer;
its relation to the general target is not a confirmed weaker keystone.

## Exact finite witnesses

The retained witness set includes 33 odd-coset vectors across Thue,
complementary, constant and two explicitly retained binary tapes,
with several orders and starts. In the three larger Thue cases the
primitive original pairs have the following exact statistics. Height
is the bit length of max(|a|,|b|), so the listed margin is an integer
lower bound and involves no rounded logarithm.

| n | d | J | v2(a*xi+b) | Height | Margin floor |
| --- | --- | --- | --- | --- | --- |
| 6 | 10 | 14 | 4909 | 4746 | 163 |
| 9 | 15 | 22 | 10916 | 10512 | 404 |
| 12 | 20 | 29 | 18617 | 17869 | 748 |

These starts use bounded rounding of the chosen proportions, not
necessarily the floor convention of L11182. Six full-image searches
at d=2n and J nearest to 1.74n produced the following local indices.

| n | Binary exponent | Ternary exponent | Remaining factor |
| --- | --- | --- | --- |
| 2 | 570 | 140 | 1 |
| 4 | 2041 | 418 | 1 |
| 6 | 4072 | 723 | 1 |
| 8 | 7201 | 1226 | 1 |
| 10 | 10691 | 1699 | 7 |
| 12 | 15478 | 2426 | 1 |

The local exponents agree with L11178; the prime 7 is retained,
not discarded. The evidence validates the retained integral image
bases' determinants and primitive content and their direct congruences.
It does not reconstruct their equality with the whole kernel image;
that equality in these searches was computed by saturated kernel and
image normal forms. The universal local statements have the written proof.

An additional 16 directly retained original forms include a Thue
case n=16,d=32,J=28 of valuation 24610 and height 23385. Each
finite same-sign pair excludes positive M with M+1<=2^(V-H), using
|aM+b|<2^H(M+1). No finite cutoff is an all-original theorem.

## Why the nonzero coefficient pair does not close the gap

L11179 supplies joint-zero vectors at the same quadratic leading
price as its ordinary first minimum. L11183 removes their common
root by a strict contraction, so a shortest vector cannot be joint
zero. A nonzero pair can still vanish at the fixed original. The
positive-integer profile control, its
[[theory/models_computation/L11189_positive_common_twist_control/_index|smooth common-twist refinement]],
and an unrestricted actual-source counterexample on the contact page
make this distinction exact. Strong log-concavity of positive deposits
does not remove it. The real-slab bound identifies a quantitative
selection problem even after the vertical line has been excluded.
The graph-lattice counterexample on the open card also
shows that a nonempty index-two coset need not contain any vector
near the first-minimum price.

The odd-coset construction is inhomogeneous: substitute
lambda_n=1+2z_n in the cleared equations. Solubility follows from
L11178. A height bound needs the actual q-exponential structure and
the strict valuation assignment inequalities; saturation and Smith
normal form alone provide no such bound. The alternative contact
supplier uses common-root removal before requesting a useful value.
The contact, slab and odd-coset suppliers are separate sufficient
conditions, not proved equivalents. They have finite tests and remain
unrefuted in their stated actual-source affordable-height scope.

The [[research/models_computation/source_arithmetic_tools/mahler/polynomial_selection|formal polynomial alternative]]
keeps the whole source and charges specialization explicitly. Its conditional
consumer permits a coefficient surcharge below (9781/3280)n^2 at specified
rectangular parameters. The useful binary direction is still an independent
selection obligation; this does not follow from the homogeneous count.
