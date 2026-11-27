---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/persistence_hankel
desc: Exact recurrence-overlap costs and Hankel identities locate the remaining H1 persistence and cofactor-height inputs.
tags: []
sources: []
created: 2026-10-26T15:05:28Z
updated: 2026-10-26T15:05:28Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/persistence_hankel

***

Let $A*W$ vanish on $[a,b]$ and $B*W$ vanish on $[c,d]$.
If $UA+VB=G$ is a polynomial Bezout relation, then $G*W$ is known to
vanish only on

$$[\max(a+\deg U,c+\deg V),\ \min(b,d)].$$

The lower endpoint pays for every backward shift. It cannot be dropped.
The actual short vanishing rows retained in the evidence give:

| Seed | Degrees | First subsequent failures | Gcd degree | Degree-based guaranteed overlap |
| --- | --- | --- | ---: | --- |
| 63728127 | 70,80 | 133,152 | 0 | $[149,132]$, empty |
| 7887663552367 | 140,160 | 266,304 | 0 | $[299,265]$, empty |

Both rows in the first line are below their forcing thresholds. No such
claim is made for the degree-140 row. Thus actual short rows need not
persist beyond their constructed windows or glue without a further
saving. The open input is an H1-dependent degree/height saving, or a
relation that supplies the missing overlap; finite coprimality does not
settle that question.

## One-row intervals

If a reduced rational module basis has degrees $\delta_1\le n<\delta_2$,
predictable degree makes every degree-at-most-$n$ pair a polynomial
multiple of the first row. Evaluation at $2/3$ multiplies its image by a
scalar. Every nonzero image therefore has the same primitive pair, exact
primitive valuation and ordinary primitive height. Multiplication alone
cannot improve those quantities. A factor vanishing at $2/3$ instead
gives the zero image. Weighted normalized lift cost can change and is
covered by the quotient lemma.

For the prescribed burst word at $n=32,34,36,38,40,42$ and
$N=\lfloor(19n+5)/10\rfloor$, the complete image has rank one and
unique original-seed primitive pair $(335035089649,384174310129)$.
Its exact primitive precision is 96. Raw minimum valuations are
96,96,96,96,100,104; the apparent final gains disappear under full
content division. At $n=44,N=84$, rank two returns with module degrees
44 and 40. The successful new direction at that transition is retained
on the [quotient-selection page](_index.md). An all-H1 supplier still
has to control such transitions and irregular shallow bursts.

## Hankel determinants

From $2W_j-3W_{j-1}=c_j$, right-to-left column operations yield

$$
\det(W_{s+i+j})_{0\le i,j<m}
=2^{1-m}\sum_{i=0}^{m-1}(-1)^iW_{s+i}
 \det(c_{s+k+j})_{k\ne i,\ 1\le j<m}.
$$

If $c_j=0$ for $s+m\le j\le s+2m-2$, only the anti-triangular
cofactor survives, so

$$
\det(W_{s+i+j})
=(-1)^{m(m-1)/2}W_{s+m-1}
 \left(\frac{c_{s+m-1}}2\right)^{m-1}.
$$

The deep state enters once, not $m$ times. Across multiple runs the
full cofactor sum is needed. The coefficient matrix of $Y$ has rank one,
so every such determinant is affine in $Y$. This does not control the
simultaneous content of its two affine coefficients.

The retained grid has $m=2,3,4,6,8$, $s=0,4,10,16,24,40,60$ on the
binary-digit ramp, prescribed burst word and actual seed 63728127.
It checks 105 affine determinants and five nonzero instances of the
single-run identity. Identically zero polynomials number 28,29,19.
The best sampled primitive margins are between 8 and 9, 16 and 17,
and 10 and 11. These are not global optima. Burst windows
$(s,m)=(16,2),(24,2),(24,3)$ all give primitive form
$3^{15}Y-2^{16}$ at precision 40, showing that enlarging a window need
not change the primitive direction. Its original-seed root is negative.

The many-run repair remains open at simultaneous cofactor content,
ordinary height and nonzero selection. The determinant identity alone
supplies none of these cofinal estimates.

## Fixed-series repairs

The constant-gap arithmetic-progression slice is already treated by the
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|existing fixed-ramp analysis]].
Its general-word transfer gap remains. A proposed fixed-real-parameter
representation using $A=Y\Omega/2$ first requires finite $\Omega$ on
the actual integer H1 slice. That input is unproved here, and the slow
formal H1 control shows that it does not follow from the word/real
hypotheses. Even with convergence, a uniform approximation theorem
would have to allow the growing number of shallow terms. No external
approximation theorem is presumed to provide either input.
