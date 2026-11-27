---
name: research/spine_potential/pointwise_slack/duals
desc: |
  Signed congruence compression retains prefix support, full index, and every historical boundary bank.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:47:00Z
---

# research/spine_potential/pointwise_slack/duals

***

## Signed replacement for positive packets

Positive packet compression pays its discarded deficits. A different
attempt uses signed relations on the original source and tolls. For an
n-edge prefix put Q=2^N, d=n+1 and z=(M,C_0,...,C_(n-1)). Normalize
the affine sum by its odd source coefficient modulo Q to obtain
a_0=1, a_(i+1)=2^B_i 3^(-E_(i+1)) modulo Q and a dot z=0 modulo Q.

[[theory/g1_tower/pointwise_slack/L8850_signed_dual_index/_index|L8850]]
proves that L*=Z^d+(a/Q)Z is the dual of this congruence lattice. A
vector with sum |v_j|W_j<1, W_j>=z_j, vanishes at the ordinary point.
The full sufficient volume condition is Q>d! product W_j, with the
primitive gcd credit g^d if the point and weights are divided by g.
The coefficient source and every leaf weight remain present.

## Three repairs and their exact limits

**Sparse support.** A nonzero short row has source denominator 2^t;
its support is precisely the source and the tolls with B_i<t. There are
no holes. A fixed number r of tolls bounds its depth by B_r, fixed along
one infinite path. Full-depth rows therefore have growing dimension.
Arbitrary signed vanishing rows are outside this shortness statement.

**Saturation.** Let R be the primitive integral annihilator of z and
R_0=R intersect QL*. Then [R:R_0]=Q^(n-1) and R_0/(QR) is cyclic
of order Q. Any full-rank numerator module Gamma in R_0, with extra
index e and rational denominator D after division by Q, obeys D*e>=Q.
Pricing both at full logarithmic size pays at least N over any complete
block partition. A cheap saturated rational space discards an integral
quotient; it does not itself price the complete joining map.

**Retained quotient.** Keeping R_0/(QR) preserves the data and is
algebraically valid. Its generator still has every toll coordinate,
and its condition is the original a dot z congruence. Cyclicity alone
does not create a fixed-dimensional arithmetic expression. A new
source-sensitive inequality could exploit the retained index at a
fractional height price; none is proved here. This is the precise
remaining arithmetic input, not a universal impossibility theorem.

## Exact complete-frame and short-row controls

For M=1 the canonical basis in L8850 gives all 256 edges of the retained
slow-clock path without a large lattice reduction. It has N=10769,
denominator 2^10769, extra index one, and complete joint numerator
height about 10813.8138 bits. The integral annihilator has height
43.1834 bits and denominator one, but extra index 2^10769.
The required joining coefficients are t_i/Q, retained explicitly in
the formula. This tests the full path, not a fixed-length extrapolation.

Exact selected short rows at 32 and 64 edges are retained as integer
numerators in the shared evidence assets. Membership, zero evaluation,
strict weighted shortness and every coordinate valuation are replayed
without their candidate lattice search. Their full denominators are
2^1058 and 2^2315. At 64 edges the primitive source coefficient has
outside height about 2300.9780 bits, and the sum of the outside heights
of its primitive nonzero coefficients is about 76604.9017 bits.
This chosen row does not provide a cheap new S-unit equation. No
optimality or lower bound over all candidate rows is claimed.

## Adaptive volume stopping with complete costs

Starting at s, take the first t>s such that

```text
2^(B_t-B_s) g_(s,t)^(t-s+1)
  >2 (t-s+1)! m_s product_(s<=i<t) W_i,
g_(s,t)=gcd(m_s,C_s,...,C_(t-1)).                       (VS)
```

The exact factor-two volume margin guarantees a short row. Actual
weights W_i=C_i and floor weights W_i=floor(2^(.951K_i)) are tested
separately. Reattaching a block to the original source keeps the
historical cost B_s+log(m_s/d_t), d_t=gcd(M,C_0,...,C_(t-1)), from
[[theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_index|L8842]].
Each full block frame additionally has denominator/index debt at least
Delta N. These terms are distinct and neither is cancelled away.

On the actual 256-edge path, VS gives cuts
0,1,4,6,13,34,185, with 3213 clock bits unresolved. The selected blocks
already owe 7556 normalization bits and 2661.1522 historical-boundary
bits. With floor weights it makes no cut. This is a failure of this
specified price rule; no bound on its unresolved tail is inferred.

The geometric repair uses cuts 0,6,256. Both blocks pass VS with actual
tolls, but their combined normalization price remains 10769 bits,
plus 204.4602 boundary bits. Their complete source/block gcds are one.

| Block | Actual volume deficit | Floor-weight deficit | Factorial price |
| --- | ---: | ---: | ---: |
| [0,6) | 55.5279 | 7.7910 | 12.2992 |
| [6,256) | 2537.5733 | 474.4298 | 1644.0530 |

Neither block passes VS with floor weights. Failure of this sufficient
volume test is not proof that no short row exists. Source-one entry,
the suffix starting at 113, and the source-seven and source-eleven long
paths are also replayed with their actual banks. No constant is reused
at changing sources.

## Number of terms and coordinate allocation

The volume guarantee pays log(d!), equal to 1692.0019 bits on the
full 257-coordinate path. Its actual toll deficit 2638.5613 beats this,
whereas its floor-only deficit 527.6810 does not.
Using a single coordinate box with allowances p_j/W_j and sum p_j<=1
retains product p_j<=d^(-d) by AM-GM, hence a price at least d log d.
The tested p_j proportional to (K_j+1)^(-2), with the first clock also
assigned to the source, pays 2072.6473 bits including its normalizing
sum, against the universal box lower bound 2057.4455 bits.

The clock-only pattern K_i=max(h,Theta(log log(i+4))), D_i=K_i has
N=Theta(n log log n), but log((n+1)!)=Theta(n log n) and
sum(1+log(K_i+1))=Theta(n log log log n). Thus the volume guarantee
cannot be charged to the proposed entropy from these clock assumptions
alone. This does not assert an ordinary infinite path with those clocks.

## Controls and surviving arithmetic problem

Exact small-module enumeration checks native minus with signed toll
coefficients and native five with multiplier five. The index formulas
remain valid in both, so geometry alone supplies no positive-three
exclusion. Polynomial inverse controls at K=24,186,348 retain their
paid entry, which fails the floor. Forward degree-2,3,4 controls retain
their return, which fails except the smallest degree-2,D=9 case.
Their finite envelope constants are not merged into one infinite c.

The full-bit normalization rule and its sparse, saturated and geometric
repairs have exact failure points. The original nonlocal source-bank
construction lies outside those barriers. An arithmetic use of the
retained quotient must relate successive block phases with the same M,
the original floor ceilings and every joining coefficient; simply
discarding the quotient or charging only the rational span is invalid.
