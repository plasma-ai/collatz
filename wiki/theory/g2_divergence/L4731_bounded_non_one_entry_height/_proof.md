---
name: theory/g2_divergence/L4731_bounded_non_one_entry_height/_proof
title: Proof of the bounded non-one entry height
desc: Integral all-one runs give a power-law height lower bound; other ternary inverse exponents cannot shrink height.
tags: []
sources: []
created: 2026-10-28T22:37:28Z
updated: 2026-10-28T22:37:28Z
---

# Proof of the bounded non-one entry height

***

**Verification.** Author-recorded proof only; no independent review.

Let an ordinary inverse prefix from positive odd y to positive odd z use
r exponents at least two and arbitrarily many exponents one. Put

    theta=log(2)/log(3),   delta=theta^(r+1).

For a run of h inverse exponent-one steps, writing u=(y+1)/2 gives

    u=3^h v,   (z_run+1)/2=2^h v,   v a positive integer.

Hence (z_run+1)/2 >= u^theta. For ANY inverse exponent a>=2,

    z_step=(2^a y-1)/3 >= y,

using y>=1 and 2^a>=4. There are at most r+1 runs of ones, including empty
runs at the ends. Repeated application yields the uniform height bound

    (z+1)/2 >= ((y+1)/2)^delta.                        (height bound)

The bound allows arbitrary positions and arbitrary sizes of the r other
exponents. It is not merely a finite depth or maximum-exponent statement.

Set H=287/115. For a realized entry y=2^s*x+d from
[[theory/g2_divergence/L4730_ge_inverse_entry_factorization/_index|L4730]],
s>=0 and 0<=d/2^s<H. Combine its bounds with G*z<=y:

    G/2^s <= (x+H) / [2*((x+1)/2)^delta-1].

For fixed r this is O(x^(1-delta)), uniformly in the scale and the later
binary length. Along late heads of one fixed divergent original,
x/P_entry -> Lambda(n)<infinity, so this upper bound divided by P_entry
tends to zero. Such prefixes cannot be a cofinal fully paid supplier.

Equivalently, any paying prefix at sufficiently late x must satisfy

    theta^(r+1) log((x+1)/2)
        < log(((x+H)/P_entry+1)/2).

Since the right side is bounded above along one original, r must grow at
least on the order of log log x. This counts non-one exponents in the
ENTIRE competing entry prefix, not an excess over the original's own
prefix complexity. It does not forbid inheriting an arbitrarily complex
original prefix, or constructing an unbounded-complexity improvement.

The asymptotic input x/P_entry -> Lambda(n) is exactly the finite positive
potential statement of
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706]].
The fully paid prefix would have z<(x+H)/P_entry, a bounded upper bound,
whereas the displayed height lower bound tends to infinity for fixed r.

The proof uses positivity in the affine price bound and in v>=1. For
3x-1 the cycle 5,7 has price 9/8 and violates G*z<=y; the all-one
cycle at 1 has shifted height zero. The ternary inequality 3<4 is also
essential: native 5x+1 has the exponent-two inverse 9 to 7, with price
5/4, which decreases height. The same classification by r does not hold
verbatim for five.
