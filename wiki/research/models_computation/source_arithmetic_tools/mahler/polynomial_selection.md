---
name: research/models_computation/source_arithmetic_tools/mahler/polynomial_selection
title: "Polynomial coefficient selection at the complete source"
desc: "Short homogeneous polynomial relations and exact specialization preserve useful finite image forms, but a uniform actual binary-coset bound remains open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T01:15:37Z
---

# Polynomial coefficient selection at the complete source

***

The target is a fully paid nonzero value at one unchanged positive ordinary
original. The complete quadratic source is the calibration, with both
exponential components retained. Polynomial degree is useful freedom only
when specialization preserves an affordable actual direction.
The uniform value conclusion remains open. All retained results below have
author standing; there is no independently confirmed weaker keystone.

## Complete source and proof sketch

Use [[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete local source conventions]]:

```text
q0=2^10/3^8, r=2/3, z0=2^38/3^27, R=32/27,
c0=-51/5, c1=(56/5)R^5, c=2^11/3^7,
E_k=sum_(i<=k)epsilon_i, w_k=r^E_k(c0+c1 R^k), h_k=z0^k w_k,
f_k=q0^C(k)h_k, H_j=sum_(k<j)f_k, S=sum f_k in Q_2,
xi=-(35+cS)/27, C(k)=k(k-1)/2.
```

For Thue, epsilon_k is binary digit-sum parity. Keep Q independent of q0
and set K_(t,j)(Q)=Q^(tj)w_(J+t+j). The intended chain is:

1. [[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|Bound the degree sum and integral coefficient height]]
   of this exact rectangular polynomial kernel. At d=ceil(3n/2),
   J=floor(9n/4), D=ceil(21n^2/25), the homogeneous coefficient bit
   length is O(n+log(n+1)), uniformly over binary tapes.
2. [[theory/models_computation/L11208_polynomial_specialization/_index|Remove exactly the rational-point factor]]
   until evaluation is nonzero, and keep the full inverse z0 column
   scale, 6561^D denominator and inverse-q weights. A nonzero
   evaluation is not yet a useful value.
3. [GAP] [[theory/models_computation/L11210_useful_polynomial_selection/_index|Select an actual primitive lambda_n odd]]
   without a coefficient surcharge reaching (9781/3280)n^2. The
   homogeneous count and the average polynomial basis degree do not
   prove this existence or height statement.
   The [[theory/models_computation/L11213_newton_useful_selection/_index|broader Newton-pivot supplier]]
   replaces that vector predicate by an odd count of exact valuation
   minimizers; its uniform useful height remains open as well.
4. [[theory/models_computation/L11209_polynomial_value_consumer/_index|Use the exact finite conductor and complete original pair]]
   to get precision minus bit height tending to infinity. Under xi=M,
   M is the same positive integer in every form and its log2(M+1)
   price is paid before contradiction.
5. [GAP] Acquire the actual native source and all original endpoint
   prices separately at each of the
   [[research/models_computation/source_arithmetic_tools/mahler/applications|seven application interfaces]].
   No arbitrary H1 tape, cofinal native selection, mixed-source
   stabilization, admissible generation or universal occurrence is
   supplied by this calibration.

The homogeneous relation may have both original coefficients zero. The
[[theory/models_computation/L11183_common_root_height_contraction/_index|exact common-root contraction]]
can remove that joint zero at the actual weighted height, but does not
preserve a claimed polynomial degree and does not exclude a nonzero pair
vanishing at the source. It is not a substitute for step 3.

## Why coefficient dimension alone is insufficient

For M_D the integral degree-D polynomial module, the exact sequence is

```text
0 -> M_(D-1) --(6561Q-1024)--> M_D -> E_D -> 0.
```

Here E_D is its evaluated rational lattice. Its rank is
#{i:delta_i<=D}, at most d+1-n, even when M_D has order n^3 coefficient
variables. The quotient identifies every zero-evaluation direction, without
losing integrality. It neither invalidates the homogeneous short relation
nor proves the useful coset affordable.

Conversely, every actual rational kernel direction has a polynomial lift:
for K=[B,C], Delta=det B, and u_j=z0^j lambda_j, use
P_free=Delta*u_free and P_pivot=-adj(B)C*u_free. Its evaluation is a
nonzero rational scalar times the actual vector. The complete primitive
original pair is unchanged up to sign. Thus a negative certificate from
one small-degree or short-coefficient basis cannot close all polynomial
linear forms. This is rational-direction lifting, not a global integral
image equality or a uniform lift-height theorem.

## Actual useful classes and complete image reduction

The [[theory/models_computation/L11211_finite_polynomial_useful_images/_index|six retained exact modules]]
use X_j(P)=2^(38d)6561^D z0^(-j)P_j(q0). Intersect with the conditions
2^s|X_j for all j and X_n/2^s odd. This guarantees the actual primitive
lambda_n odd. The least s and index are certified independently by HNF
membership, after certifying the whole coefficient lattice by Smith form.

| n,d,J,D | Coefficient rank | Least s | Index exponent | Selected coefficient margin | Selected complete-image margin |
| --- | --- | --- | --- | --- | --- |
| 4,8,7,8 | 5 | 156 | 391 | -974 | 759 |
| 4,8,7,10 | 15 | 153 | 384 | -298 | 759 |
| 4,8,7,11 | 20 | 153 | 384 | -221 | 759 |
| 4,8,7,12 | 25 | 152 | 380 | -178 | 759 |
| 4,8,7,16 | 45 | 152 | 380 | -189 | 759 |
| 4,6,9,14 | 17 | 76 | 114 | -228 | 709 |

These are selected witnesses, not optimal coefficient norms. The coefficient
search is repaired by mapping the whole useful local lattice to both original
coefficients, attaching lambda_n modulo 2, and reducing the complete image
while retaining polynomial preimages. The parity factors through this image:
a zero pair has Lambda=0 and therefore lambda_n even by L11178.

The five d=8 image witnesses give the same primitive pair, with exact
precision 2037 and bit height 1278. Their polynomial coefficient bit lengths
range from 4071 to 15271. Their final pair gcd is one; exact evaluation and
cancellation in the two-coordinate map produce the small source pair. Large
formal coefficients do not impose that same lower bound on the final pair.
The optimized-parameter example gives precision 2194 and bit height 1485.
Every original pair includes all heads, denominator clearing and individual
content. No finite margin is an all-original theorem, and these examples do
not improve on the largest already-retained finite source range.

The uniform image alternative still needs a source-specific exclusion of a
persistent rational line. The
[[theory/models_computation/L11202_binary_image_useful_consumer/_index|source-lattice first-minimum equivalence with irrationality]]
clarifies that separate supplier. It does not classify the present polynomial
coset, the weighted L11182 coset, a second-largest-minimum bound or interval
EVI as equivalent.

## The available quadratic coefficient budget

Write h=8log2(3), v=10, g=h-v. For d=c*n+O(1), J=beta*n+O(1),
D=delta*n^2+O(1), the homogeneous degree threshold is

```text
delta0(c)=(c/2-1/3)/(c-1), c>1.
```

A useful coefficient supremum 2^(eta*n^2+O(n)) would leave leading margin

```text
G-eta,
G=v*((beta+1)^2+1)/2-g*(c^2/2+beta*c)
  -h*(delta+beta^2/2).
```

For delta approaching delta0(c), the maximum over positive shifts is attained
at beta=v/g-c when positive. Optimizing c gives

```text
c*=1+sqrt(h/(6v)), beta*=v/g-c*,
G*=v^2/(2g)-h/2-2sqrt(hv/6).
```

The explicit rational choice c=3/2, beta=9/4, delta=21/25 retains

```text
G=1645/16-(6297/100)log2(3)>9781/3280.
```

The useful coefficient theorem need not attain the homogeneous O(n) bound:
any fixed quadratic surcharge below 9781/3280 suffices. Proving that
representative exists remains the hard step. The local binary index and
extra coefficient variables do not provide a covering-radius estimate.

## Formal-order specialization control

This auxiliary Padé calculation is distinct from the complete source.
Let sigma_k=popcount(k) mod 2, u_k=3-sigma_k, and let a_j(raw) be the
signed cofactors of the n by n+1 matrix with entries
u_(k-j)*Q^C(k-j), n<=k<2n, 0<=j<=n. For increasing rows and columns,
the convex assignment cost has a unique minimum. The reversing indexing
makes its arguments n in j places and n-1 in n-j places. Hence

```text
ord_Q a_j(raw)=n*C(n-1)+j(n-1),
v2(a_j(raw)(q0))=10[n*C(n-1)+j(n-1)]
                +j*sigma_n+(n-j)*sigma_(n-1).
```

The quadratic assignment difference is at least 10 after specialization,
whereas the binary unit perturbation in a swap is at most two. Thus the
unique least-valuation term persists. Remove the polynomial gcd. It has
Q-order n*C(n-1); its remaining binary valuation contributes one common
offset c_n to all deviations from ten times formal order. Integrality of
the gcd and of the normalized column-zero polynomial gives
-n*sigma_(n-1)<=c_n<=0. The correction is therefore O(n).

For n=4^m, sigma_n=1 and sigma_(n-1)=0, so the correction at column n
minus that at column zero is exactly n. A uniform O(1) correction is false.
At n=4 the retained executable reconstruction gives deviations 0,1,2,3,4.
Odd integer weights instead have an odd unique leading coefficient and
exact binary specialization order. Neither observation converts an
odd-prime finite-field formal unit into the required actual binary coset.

## Controls and the surviving repair

The signed cycles through 5 and 17 and quinary cycles through 13 and 17
have no supplied complete quadratic-Thue native representation. The ordinary
inequality 2^K<=|aM+b| for a nonzero integer value applies to them as well.
No generic local-survival inference, changing positive finite lifts or
unpaid parameter approximation is used here.

The first repair obtains the actual binary class but leaves a small
representative unproved. The second obtains useful finite image forms but
leaves uniform source-line escape unproved. Both survive their first tests.
A further attack must control a useful direction in the specialization
quotient or the complete image, with the stated full price. More polynomial
variables, failed finite bases and finite-system obstructions alone do not
settle that link.

A concrete continuation applies the
[[theory/models_computation/L11185_weighted_odd_dual_distance/_index|general parity-dual transference estimate]]
to the coefficient lattice M_D(s) itself, with character X_n/2^s.
If epsilon is the distance of its half-character to the dual lattice,
a lower bound epsilon>=2^(-eta*n^2-C*n), eta<9781/3280, would produce
a useful coefficient vector at the required price, up to a polynomial
dimension factor. The exact specialization quotient supplies the constraints
that this character is integral on (6561Q-1024)M_(D-1). The
[[theory/models_computation/L11215_polynomial_degree_metric_certificates/_index|six actual dual-distance brackets]]
retain that entire submodule and verify the specialization adjoint.
They settle the finite metric within one to three binary exponents,
but give no cofinal lower distance bound. The
[[research/models_computation/source_arithmetic_tools/mahler/polynomial_pivots|integral-degree and complete-image analysis]]
keeps that gap separate from the explicit high-degree image refund.
Such a source-specific lower bound is not proved. This uses the general
transference lemma on a different lattice, not an equivalence with L11182.
