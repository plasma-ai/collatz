---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/two_images
title: 'Two evaluated images of an auxiliary lattice'
desc: |
  The open uniform bound, exact local dependence and complete small-profile tests.
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T05:16:25Z
---

# Two evaluated images of an auxiliary lattice

***

Use q=8/9, t=1024/2187, the exponents e_k and the kernel of
[[theory/g2_divergence/L4986_p5_perturbed_auxiliary_forms/_index|L4986]]. For even n let m=9n and ell=n/2;
P_X is the degree-m truncation of Q_X F. Let D=3^(m^2+n^2+8m+n)
and V=3m(m+2ell+1)/2+10(m+ell+1).

The estimate [[theory/g2_divergence/L4989_perturbed_two_image_bound/_index|L4989]] is **open**. A single very accurate rational
approximant can equal the proposed rational seed exactly. Positivity of a
valuation/height margin does not itself exclude that possibility. This is
the exact step at which the generic pigeonhole argument stops.

A sufficient constructive repair is the following finite-matrix assertion
for arbitrarily large even n, uniformly over the required local profiles:

```text
There are X,Y in ker_Z A such that
  P_X(t)Q_Y(t)-P_Y(t)Q_X(t) != 0,
and log_2 max(||X||_infinity,||Y||_infinity)
  <= eta n^2+o(n^2), with eta < 135-82 log_2(3).    (P8)
```

The allowable coefficient is about 5.03. If (P8) holds for one infinite
binary-perturbation sequence, the clearing and valuation bounds of [[theory/g2_divergence/L4986_p5_perturbed_auxiliary_forms/_index|L4986]] show that F(t) cannot be rational:
for fixed a/b, one of bDP_X-aDQ_X and bDP_Y-aDQ_Y is nonzero, is divisible
by 2^V, and has real size at most a fixed multiple of D*2^(eta n^2+o(n^2)).
Its lower divisibility bound eventually exceeds this upper bound. The two
distinct images, not mere linear independence of X,Y, supply nonvanishing.

Generic pigeonholing supplies one short vector, not (P8). A short integer
kernel basis also cannot be inferred from the one-vector bound. The proof
has not silently promoted either assertion. The remaining hard step is a
uniform height bound for two distinct images of this explicit lattice.

[[theory/g2_divergence/L4990_auxiliary_kernel_rank_escape/_index|L4990 proves that the full evaluated image has rank two for every binary profile and every even n>=4]]. Its polynomial-division identity identifies the zero-image subspace exactly. Therefore a uniform last successive-minimum bound on a common unbounded set of orders implies (P8). That quantitative bound is open; rank two of the whole space gives no height bound. The same theorem gives a weaker sufficient nonzero-error test by escaping a congruence sublattice of index 2^(27n+10). [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/_index|The kernel-geometry argument records the finite escape tests, higher three-adic content and failed generic height inferences]].

This hard step has a finite local formulation. Put r=m-n. Subtract
`sum_(k=0)^r q^e_k t^k` times Q_X(t) from P_X(t). In an image determinant
that common term cancels. Divide the remaining first coordinate by
`q^e_r t^r`. Both the matrix A and this determinant then depend only on

```text
epsilon_(m-n+2),...,epsilon_(m+ell+1),              (P9)
```

a block of n+ell bits. The earlier prefix merely translates and rescales
the first image coordinate, operations that preserve a nonzero determinant.
Thus the first test need not enumerate whole prefixes or ordinary orbits.

Exact lattice reduction and rational evaluation found two distinct images
for every one of the 64 profiles at n=4 and every one of the 512 profiles
at n=6. Their worst required coefficient heights were respectively 11 and
20 bits. Their certified pair margins use the uniform bound (P6) and the
integer clearing (P5), not an observed first-remainder valuation. The
finite evidence reconstructs these profiles from exact integers.

The minimum certified margins over those complete profile families are 48
and 125 bits. For the binary-digit-parity sequence the second construction
also passed the following larger exact tests:

| n | m | two-image coefficient bits | certified pair margin |
|---:|---:|---:|---:|
| 4 | 36 | 7 | 52 |
| 8 | 72 | 26 | 246 |
| 12 | 108 | 63 | 583 |
| 16 | 144 | 120 | 1061 |
| 24 | 216 | 289 | 2445 |
| 32 | 288 | 527 | 4404 |
| 48 | 432 | 1213 | 10045 |

Here a certified pair margin is
`V-bit_length(D)-coefficient_bits-2`. Both forms obey the uniform valuation bound of L4986, and the extra two bits bound 1/(1-t)^2. This test
does not rely on selecting the form that happens to have the larger exact
remainder valuation. The concrete smallest form at n=48 has exact error
valuation 316903 and primitive height 303123 bits, but that stronger
single-form observation is not the two-image certificate.

These complete local tests are **proved finite facts**. They do not prove
(P8) as n grows. In particular, replacing two distinct image vectors by two
linearly independent coefficient vectors would lose the key requirement.

For an explicit rational control, take F(T)=1/(1-T),
Q_1=8^m(1-T), Q_2=q^m T Q_1, P_1=8^m and P_2=8^m q^m T.
The two coefficient vectors are independent, but both remainders vanish
identically and their evaluated image determinant is zero. This control is
outside the quadratic-gap hypothesis; it refutes only the generic inference
from coefficient independence to nonzero error at a proposed rational value.

For multiplier five, the corresponding raw quadratic margin is already
135-82log_2(5)<0, since 5^82>2^135, before any coefficient-height allowance.
Thus this norm argument supplies no quinary exclusion. The positive signed
periodic cycle has no increasing-gap tail and remains outside this class.
Even a proof of (P8) would cover only gaps j+epsilon_j. Arbitrary marked P5
histories need not have such gaps; deleting intervening letters changes their
affine carries and selected translation. No covering theorem is supplied.
