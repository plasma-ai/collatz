---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/selection
title: "Selecting a paid subspace with a nonzero original remainder"
desc: "Source-pair rank and weighted image valuation give distinct sufficient tests; exact failures of automatic selection leave a cofinal subspace choice open."
tags: []
sources: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T15:56:15Z
---

# Selecting a paid subspace with a nonzero original remainder

***

Use the notation of [the whole sketch](_index.md) and
[[theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_index|the six-direction theorem]].
Let $\Gamma=V\cap\mathbb Z^{2n+1}$ be a rational subspace's saturated
integer lattice with a basis bounded by $R_n$. For any integer basis $K$,
define

$$\alpha=\min_{r\in K,\ k:r_k\ne0}
\bigl(v_2(r_k)+3u_{n+1-k}\bigr),\qquad
\beta=\min_{r\in K:m_{n+1}(r)\ne0}v_2(m_{n+1}(r)).$$

Set $\beta=+\infty$ if the moment vanishes identically. These are
basis-independent: coordinate images and the moment image are additive
ideals after clearing a fixed odd denominator, and their minimum valuations
are attained on any integer basis. Always $\beta\ge\alpha$.

If $\beta-\alpha<51n+10$, take a member of the bounded basis attaining
$\beta$. Its coordinate minimum is at least $\alpha$, so its weighted
excess is at most $\beta-\alpha$. The entire remainder is nonzero by
[[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_index|L4485]].
If the first moment vanishes identically, the same argument may start at
the first live row $i_0$, provided all intervening rows vanish on the
plane; its sufficient threshold is $54n+7+3(i_0-2n)$.

A different sufficient test is rank two of the map $r\mapsto(A_r,B_r)$.
Then for any fixed $w$ at least one member of a bounded basis has
$B_rw-A_r\ne0$. The complete cofinal consumer applies in either case.

## Exact failures of automatic selection

Several independent kernel directions can have pair rank one. Take a
relation on columns $0,\ldots,2n-k+1$ annihilating rows $2-k,\ldots,n$.
Its $k$ consecutive column shifts all kill the required rows $1,\ldots,n$.
The extra preceding rows remove the truncation boundary terms, so their
Padé pairs are common scalar multiples. In retained examples the TM
$n=6$, $k=2$ chart is paid at 259 bits. The repeated $1010010100$ word
at $n=6$, $k=3$ has an 819-bit raw chart, but joint saturation gives a
277-bit basis. Both have pair rank one and $\beta=\alpha$, so the
weighted alternative succeeds. Independent directions alone do not supply
pair rank two, but rank one is not a failure of every selector.

A paid plane can fail the weighted test. For the same periodic example
multiply the index polynomial by

$$p(X)=3^{2M+5}X-2^{3M+7},\qquad M=108.$$

The retained saturated two-plane has basis vectors of at most 627 bits,
within $R_6$ (bit length 694), but pair rank zero and
$\alpha=6$, $\beta=331$. Its gap 325 exceeds $51n+10=316$.
The first live rows of its two basis vectors are seven and eight,
with thresholds 316 and 319, both insufficient.

Exact integral factor removal repairs this particular obstruction. If
$R=(dX-a)S$ with $d>a>0$, a maximal coefficient of $S$ and the next
coefficient recurrence give

$$(d-a)\|S\|_\infty\le\|R\|_\infty.$$

After removal and saturation the retained plane has a 277-bit basis,
pair rank one and $\alpha=\beta=0$. This is the evaluation-factor
repair of [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470]], with every integer factor retained.

Scalar Padé primitivity still does not force the weighted test. At TM
$n=6$, let $T$ be the retained polynomial kernel vector also killing the
preceding row, and $U$ its explicit companion. In the column-index
variable $X$ form

$$R(X,Y)=(243X-128Y^{108})T(X,Y)+Y^{111}U(X,Y).$$

The full specialization, followed by its complete integer gcd, is a
506-bit paid vector. Its source pair is nonzero and its Padé numerator
and denominator are coprime: exact reductions modulo 101 and 1009 have
preserved leading degrees and gcd one. Nevertheless its first live row
is seven and its weighted excess is 332, exceeding 316. Thus removing
all common Padé factors and evaluation roots does not prove this scalar
weighted assertion.

The companion is a tested repair outside that obstruction's hypotheses.
Jointly saturating the mixed vector with $U$ gives a two-plane with basis
heights 134 and 480 bits, respective weighted excesses 0 and 16, and
$\beta-\alpha=16$. Its pair rank is still one. This is a finite repair
of the weighted selector, not a source-pair-rank argument.

Removing a common primitive Padé factor with nonzero constant term
preserves the original vanishing order. Its quotient is integral by
Gauss's lemma and has coefficient norm at most
$2^{2n}\sqrt{2n+1}$ times that of the original denominator: bound its
Mahler measure by that of the original polynomial, then use the root
coefficient inequality. This is only an $O(n)$-bit loss and fits the
eventual quadratic slack. Removing a monomial can change the anchor and
is not covered by this argument. The coprime example already survives
this common-factor repair.

## Primitive exterior division and phase tests

Raw polynomial independence need not survive specialization. In the
retained artificial tests, replacing independent rows by
$R_0+(9Y-8)^jR_j$ collapses the raw evaluated rank to one. Dividing the
common exterior polynomial factor restores ranks two and four in the
two tested cases; the common-factor degrees are one and six. The checker
recomputes every minor and division before clearing the complete $9^d$.
It also checks that the integer chart spans that exterior plane and that
the retained joint saturation is primitive. These tests address the
division itself, not just examples with constant common factor.

Every distinct phase of $1010010100$ repeated (least period five) and
$1010010101$ repeated (least period ten) has a retained paid two-plane
at $n=6$. The 15 exact cases have pair rank two, basis heights 72--117
bits and $\beta-\alpha\le1$. The least-period-ten phases zero and two
have gap one; the others have gap zero. Thus equality of the two image
valuations is not being assumed. Each phase is a diagnostic word; these
are not an ordinary integer source or an infinite-orbit witness.

## The exact remaining input

The quotient reduction in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/_index|the source-pair quotient]] gives another sufficient route: exact root division supplies a paid nonzero pair and a uniform area bound leaves at most one candidate source line. Its cofinal arithmetic classification remains open. The subspace and weighted criteria below remain sufficient alternatives.

For each fixed binary word, choose cofinally many paid subspaces, with
the full original-prefix price, that have pair rank two or pass the
weighted image test at their first live row. One may enlarge a plane
using companions and saturate jointly, provided the whole resulting
basis stays paid. The six-direction theorem supplies dimension and a
uniform price, but its cube fiber does not select the needed moment
image. The tests above leave this conditional input open.

The next construction should exploit how the cube fiber or its primitive
exterior changes under adjoining a companion, retaining exact image
valuations and height at each enlargement. The coprime near-root example
is a minimal test: scalar repairs fail there while a joint repair works.
No finite table or generic independent-family count settles the cofinal
choice. A bound on a designated odd class, as in the terminal alternative,
would also suffice and remains a separate open route.

## Controls and integrality

The algebra works for the reflected $3x-1$ map and for $q=8/25$.
For the shortcut conventions, $5\mapsto7\mapsto10\mapsto5$ is a
$3x-1$ cycle, and $1\mapsto3\mapsto8\mapsto4\mapsto2\mapsto1$ is a
$5x+1$ cycle. Their bounded schedules do not meet the growing-ramp
hypothesis. The multiplier-five substitution changes the denominator
and exterior evaluation factor to 25 and 33 and leaves the whole
integer consumer's leading margin negative. Thus these calculations
exclude neither cycle.

The one positive integer enters only at the original identity
$F(z)=w=1+b_0$ and the cofinal nonzero integer $Bw-A$. In the reflected
case $w=1-b_0$. Exact complete tails, the original source and all prefix
denominators stay in that consumer. No positivity or real convergence
has been used to turn a formal word into an integer source.
