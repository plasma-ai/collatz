---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_images
title: Joint order images and primitive lifts
desc: |
  Complete evaluated order lattices, retained rank-two witnesses and
  nested-cut calibrations. Odd saturation and bounded witness search
  are kept separate from a structural height theorem.
tags: []
sources: []
created: 2026-10-24T21:29:02Z
updated: 2026-10-24T21:29:02Z
---

# Joint order images and primitive lifts

***

Use the series F and seed nu=-F(2) from [the return coordinates](returns.md).
For R=Z[1/3], degrees p,q and precision M, consider

```text
deg P<=p, deg Q<=q, QF-P in X^M R[[X]],
Gamma={(Q(2),P(2)) in Z^2 from such pairs}.
```

[[theory/g2_divergence/L1015_order_image_odd_saturation/_index|L1015 proves the rank threshold and complete-image construction]].
The evidence computes a saturated integer kernel of all order equations,
then the two-dimensional integer image and its 3-saturation. It discards
zero-evaluation directions; it does not count their formal dimension as
useful arithmetic. When p+q<M the image has rank at most one. At the
threshold p+q=M a second evaluated direction can appear.

## An actual finite return with both endpoint banks

Take the first 36 bits

```text
111011101110111011011011011011101110
```

of the fixed P5 source used in the evidence. The full source and positive
completion are reconstructible from the retained exact data. Times zero
and 36 are actual pd endpoints, of depths three and two. Every return
between them belongs to the same positive integer orbit.

For q=18,p=17 the complete image is rank one with generator
`(1385087736237,2551932246757)`. For q=p=18 it has rank two and
index 1102417 in Lambda_36. Its primitive pair

```text
(A,B)=(1387505,2611081),
A+B=3998586<2^22,
A nu+B in 2^36 Z_2                                  (1)
```

has no positive integer root and surplus greater than 14. Its integer
polynomial lift evaluates to 3(A,B); the odd content three loses no
dyadic precision. Its largest polynomial coefficient has 23 bits.
Thus the finite improvement is not obtained by an unpriced rational
normalization.

A second retained pair at M=30 is `(65203,-6533)`, with integral
polynomial lift content `3^10` and largest coefficient of 38 bits.
Its nonintegral root is `6533/65203`. At the least prefix realizer
14656231 its value is exactly `890*2^30`; a finite surplus need not
exceed the size of the one integer seed.

The complete P and Q coefficient lists, evaluation content, precision,
positive completions, exact pd labels and endpoint banks are in
[evidence/assets/integral_lifts.json](evidence/assets/integral_lifts.json).
The entry point verifies the order equations and every evaluation
from those coefficients, independently of the kernel producer.

## Nested cuts and normalization scope

For the fixed P5 source, q=floor(M/2), the complete images give:

| M | index at p+q=M | bounded-search surplus lower bound | index at p+q=M+1 | bounded-search surplus lower bound |
|---|---:|---:|---:|---:|
| 36 | 1102417 | 14 | 1 | 17 |
| 50 | 13419287807 | 11 | 1 | 25 |
| 61 | 88911836228 | 12 | 2 | 30 |
| 72 | 2206686056907773668 | 9 | 1 | 35 |
| 86 | 2715643523896811268383 | 12 | 1 | 43 |
| 96 | 120209464776694093647646009 | 7 | 1 | 48 |

The candidate search uses coefficients from -4 through 4 in a reduced
image basis, removes the full evaluated content, and rejects positive
integer roots. These are witness bounds, not optima over the image.
The complete-image calculations are also made at seven successive
cuts on the quadratic-drift and deep-excursion sources. Rank-one
plateaus and eventual periodic tails remain visible; no finite sample
supplies an all-word bound.

For a rank-two image of index `J=2^e j`, j odd, L1015 proves

```text
[Lambda_M:Gamma^odd]=2^e,
2^e Lambda_M subset Gamma^odd.
```

In particular odd J makes the odd-normalized image all of Lambda_M.
Larger coefficient combinations can therefore improve the table's
balanced-family witnesses. Two retained examples are:

| M | J | primitive pair | precision | total evaluated content | largest coefficient bits |
|---|---:|---|---:|---:|---:|
| 36 | 1102417 | (54287,-120713) | 35 | 6614502=6J | 45 |
| 50 | 13419287807 | (-2676913,2787767) | 48 | 483094361052=36J | 71 |

The raw target pairs were multiplied by 2J and 4J respectively before
clearing powers of three. The final content loses exactly one and two
bits. This explicitly shows that a failed small coefficient search does
not rule out the odd-normalized family.

## Open structural estimate

Containment in Lambda_M and odd saturation identify arithmetic freedoms.
They do not bound useful primitive height, the lift coefficients or
nonvanishing on a selected sequence. The missing implication must use
the full source and pd return geometry to control those quantities
together. A statement that every finite computation returns a lattice
vector is not a proof that such a structural estimate is impossible.
The [full-tape Hankel construction](hankel_height.md) supplies one
infinite nonvanishing mechanism against which to test a height estimate.
Fixed seeds 1,27,101 and both control cycles are retained as checks on
claims that would otherwise prove an unconditional integer exclusion.
