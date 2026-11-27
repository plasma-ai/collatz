---
name: theory/models_computation/L11244_cofinal_useful_contact_families/metric
title: "Exact costs and failed shortcuts for the useful family"
desc: "Native families, nonunit indices, primitive-content failures and fixed-source controls isolate the remaining cofinal coefficient bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T01:06:39Z
---

# Exact costs and failed shortcuts for the useful family

***

Every family below uses K=2J-1 and D=J+1 unless explicitly stated
otherwise. Norms refer to actual integer endpoint quadratics. The
[evidence](evidence/_index.md) retains the complete inverses and
recomputes all source evaluations and original prices.

| J | inverse max column l1 | payer B | max row l1 | useful / nonzero rows |
|---|---:|---:|---:|---:|
| 2 | 7 | 28 | 7 | 3 / 3 |
| 3 | 3 | 8 | 2 | 4 / 5 |
| 4 | 14 | 168 | 78 | 19 / 19 |
| 6 | 51 | 1892 | 836 | 39 / 42 |
| 8 | 18 | 672 | 281 | 72 / 72 |
| 12 | 126 | 9412 | 3347 | 156 / 156 |
| 16 | 117 | 16664 | 6118 | 272 / 272 |
| 24 | 326 | 61052 | 22764 | 600 / 600 |

The selected minimum-norm useful rows have full primitive precisions
53,88,116,177,235,346,457,683. None passes the strict original
payer. These finite originals vary; no small-source or changing-lift
infinite-path inference follows. The inverse reductions are witnesses,
not asserted closest vectors.

## Rank and index distinctions

Keeping K=2J would invalidate automatic product-rank acquisition.
At J=2 there are only three products for four jets. At J=3 the
word 0010001010 has product rank five rather than six, despite
normal H_J. Its adjacent recurrence T^4-1 fails before six shifts;
deficiency does not force that recurrence's full continuation.
The one-contact loss avoids both obstructions.

Odd normality does not imply a primitive contact image. For J=3,
word 0111011110 has det H_J=3 and index=scalar=3. Its first nine
letters have minimum period nine, exceeding D=4. Its complete native
source is y_0=112648814349183729525376, with original
n=35263976665831428373159. Thus nonunit indices are not confined
to prefixes of period at most D, even on the cofinal odd class.

Even delta<=abs(det H_J)^2 is false. At J=2, prefix 011010 gives

    C=[[1,-1,1],[2,0,-2],[1,0,3]], det H_2=-2.

Its image index and least scalar are both eight, whereas the squared
Hankel determinant is four. The structured bound Delta^3 is attained.
All normal words of lengths 3J at J=2,3,4 give counts 38,312,2872;
nonunit images occur on 6,42,296, respectively. Prime support and
the proved structured scalar bound are checked throughout that grid.

## Full content does not automatically refund the scalar

Periodic stress words can have costly displayed inverses. At
J=6,12,16,24 the retained least scalars are
25,227529,142635249,236959760841976384. Their full image indices
are computed separately.

For the period-seven prefix 0101111 repeated through 19 letters,
J=6, a useful row has norm 152 and full original content 20371905,
not divisible by the scalar 25. Its original is
176743800916421313899291695721788649749159. The exact quadratic
and primitive polynomial are retained with the evidence. At J=24,
the maximum odd original content over all 600 useful rows is
55988785575, less than the scalar's odd part 3702496263155881.
No member of that displayed family refunds the entire odd scalar
as a content factor. This does not rule out other integral lifts.

Periodic prefixes have a separate cheap repair: if period a=D
continues through D+K letters, Y_D-Y_0 has contact K, norm two,
weighted norm 1+r^D and positive value. Its degree-one strict
original price is (y_0+1)(1+r^D)<q^K odd(g)/9. The retained
periodic examples through J=48 satisfy every identity but fail this
strict payer at their large finite originals. The odd nonperiodic
index-three word above prevents promoting this repair to a general
classification of expensive images.

A fixed-image correction also gives no free precision. If a square
T is corrected by solving U=(q-pz)^(-1)T to contact K and clearing
denominators, its source image is a scalar multiple of T's. Full
primitive original division removes that scalar, leaving exactly
T's primitive polynomial. On word 0010001001, J=3, the constant-jet
square correction requires denominator 128^6. The variable family
in the proof avoids fixing that source image in advance.

## The quantitative control

For the fixed ceiling-3/2 source y_0=7, the same construction is
useful at normal indices and has 2^K dividing every value. Since
y_i+1<=(3/2)^i*8, every useful member satisfies

    norm1(Q) >= (4/3)^K/216.

This orbit is infinite and nonperiodic by the repeated-block argument,
so its normal, also odd-normal, indices are cofinal. A polynomial or
subexponential coefficient bound uniform over all binary words is
therefore false. The control's critical rate log2(4/3) is smaller
than the native allowance log2(128^2/243), so it does not refute
the proposed native exponential bound.

At J=3,8,16,24 this unchanged source gives selected useful values
-288,-98304,-6442450944,-422212465065984, with valuations
5,15,31,47 and norms 10,61,1652,158148. The full families include
individual zero values. The 3x-1 cycles through 5 and 17 have ratios
9/8 and 2187/2048, opposite-sign defects -1 and -139, and zero
reflected growing source; they fail the positive native chart.
The 5x+1 cycles through 13 and 17 have ratio 125/128<1, failing
p>q. No control is excluded by the finite rank theorem.

Generic minor bounds on C give exp(O(K log K)), because its entries
are bounded by K. The structured adjugate construction also retains
growing logarithmic costs. These inadequate upper estimates are not
lower barriers to a better inverse. The exact open input remains a
cofinal fully paid family at the native fixed exponential rate.

## Structured inverse obstruction and filtered repair

[[theory/models_computation/L11246_periodic_inverse_square_ideal/_index|L11246 refutes the unqualified first-power Hankel-pair transfer]]
by a periodic square-ideal family, also at odd-normal indices. Its finite
positive originals vary, and its period row remains separately useful.
[[theory/models_computation/L11247_commuting_filter_inverse_bound/_index|L11247 prices a complete inverse through a commuting unit filter]]
and proves a uniform rate for sparse periods with late defects. That
restricted class already has a cheaper linear period-row exclusion.
The [[research/models_computation/source_arithmetic_tools/logarithms/inverse_filters|rational-filter repair]]
retains an exact mean-energy counterexample and minimax witnesses, while
the cofinal source-conditioned radius and whole-image metric remain open.
