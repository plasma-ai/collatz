---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/failed_repairs
desc: "Exact ordinary-unit paths refute specific local digit descents; neither those paths nor relaxed size and character controls refute full unit closure."
tags: []
sources: []
created: 2026-10-27T18:18:52Z
updated: 2026-10-27T18:18:52Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/failed_repairs

***

The failed local input was a strict monotonicity on filtered ordinary
unit paths with exact sum closure. A reversal of a primitive full source
would contradict such a monotonicity, but the stronger local assertion
is false. The full cyclic seam is the missing hypothesis in these tests.

## Distance, positional order and interactions

[[theory/g0_cycles/L2848_balanced_unit_gap_contraction/_index|The gap-expanding pair]]
$445,581\to433,593$ at $(17,27)$ and the contracting pair
$695,1391\to719,1367$ at $(29,46)$ both have exact sum closure,
distinct initial values above one, primitive concatenation, nonconstant
absolute half-height, zero inverse additions and starts prime to three.
Their gaps are $136\to160$ and $696\to648$. Neither is a closed source.

For ternary order, compare $(z-1)/2$ from its least significant digit.
The filtered unit pair $865,4511\to911,4465$ at $(41,65)$ has input
low trits $(0,2)$ and output low trits $(2,0)$: the first unequal
position is zero in both cases. Its closing defect is 3600, not zero.

[[theory/g0_cycles/L2849_strict_separated_trit_potential/_index|Separated digit potentials have an equality rectangle]].
Interactions can distinguish it, but three explicit interaction repairs
have both signs. For $d_j(z)$ the trits of $(z-1)/2$, define

$$F_1(z)=(\sum_j d_j)^2,\quad F_2(z)=\sum_{j<k}d_jd_k,
\quad F_3(z)=\sum_j d_jd_{j+1}.$$

The changes $F(X)+F(Y)-F(x)-F(y)$ are:

| pair | cell | $F_1$ | $F_2$ | $F_3$ | $((z-1)/2)^2$ |
| --- | --- | ---: | ---: | ---: | ---: |
| $445,581\to433,593$ | $(17,27)$ | 8 | 4 | 8 | 888 |
| $1319,4751\to1367,4703$ | $(41,65)$ | -24 | -10 | -2 | -81216 |

The second pair passes the same filters and has closing defect 3384.
The evidence rebuilds every path and word from its integer start.
These examples refute the displayed potential signs, not all possible
correlated or word-dependent weights.

## Trit swap loses the counting domain

Exchanging the position-one trits between $(445-1)/2$ and $(581-1)/2$
gives inputs $(433,593)$, preserving positivity, ordinary odd integrality
and the sum. Their next 17-step paths end at $(1,577)$, with totals
$(40,27)$. Thus the map exits both the original total cell and exact sum
closure; one path reaches one. It is not an involution on the counted
objects.

More generally, a nontrivial single-trit swap changes an odd input by
$2\cdot3^j$ times 1 or 2, hence has 2-adic valuation one or two.
An unchanged exact itinerary of total $E$ needs input difference divisible
by $2^{E+1}$. For $E\ge2$ the old word cannot be preserved. Allowing
new words is a distinct possibility, but their cell and seam conditions
require proof; this particular swap fails them.

## Size and reciprocal-character repairs

For nonnegative height, the elementary word estimate gives only

$$|G|/M\le\frac{2^{a+h}}M\big((3/2)^t-1\big),$$

which is not uniformly below one. The rational unit cycle with denominator
1753 and word $(1,1,1,1,1,1,1,4,1,3,1,4)$ has ordinary sum at every
cut, minimum value $2599/1753>1$, minimum $|U|=2355/1753>1$ and
minimum $|G|=2355>M=1753$. Its unit $(6,10)$ half cell is empty.
Its difference is not ordinary. It therefore defeats replacement of
full $M$ integrality by these size conditions, not an estimate genuinely
using both ordinary coordinates. The exact values are evidence inputs.

For a positive coprime $3x+d$ cycle, adjacent values obey

$$\left(\frac yx\right)=\left(\frac2x\right)^e\left(\frac dx\right),
\qquad
\left(\frac xy\right)=\left(\frac{-3}y\right)\left(\frac dy\right).$$

Multiplying quadratic reciprocity around the cycle cancels all forcing
symbols. With $E=\sum_i((x_i-1)/2)((x_{i+1}-1)/2)$,

$$\prod_i\left(\frac2{x_i}\right)^{e_i}
=(-1)^E\prod_i\left(\frac{-3}{x_i}\right),\qquad
\prod_i\left(\frac{-3}{x_i}\right)
=\left(\frac d3\right)^n(-1)^K.$$

For even $n,K$ the last product is one, so the corrected reciprocal
weight is identically one. This is the adjacent-character failure already
represented by L2833, not a new source supplier. Its complete weighted
counts on the four changed-forcing test cells are simply 36,8,16,24.
The same local identities transport to the native sign/multiplier controls.

## Exact remaining input

The attempts separate into proved coding, false local strict inequalities,
and an unknown source-to-target identity. The same ordinary unit source
must retain $\epsilon=\delta=0$, full $D,M$, its actual periodic and
antiperiodic seams, zero full carries and the complete inverse-digit data.
A positive energy on that source is insufficient when all its terms may
belong to paired full words. A proved relation to legal half-word
membership is still missing. No example above lies in that full source
domain, and no universal prohibition on a stronger arithmetic identity
has been established.
