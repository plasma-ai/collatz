---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/integer_spans
title: The span-or-repeat route for positive languages
desc: "Fixed-source integer consumers, an expensive periodic direction and a tested nonperiodic repair."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# The span-or-repeat route for positive languages

***


The three literal shortcut languages have fixed affine multipliers:

| Words | A | B | Offsets |
| --- | ---: | ---: | --- |
| 1101110 / 1110110 | 243 | 128 | 287 / 251 |
| 110 / 101 | 9 | 8 | 5 / 7 |
| 11110111000 / 11110110100 | 2187 | 2048 | 2363 / 2491 |

A positive orbit in a language satisfies $Bx_{m+1}=Ax_m+c_m$ with the
same original $x_0$. Put $r=A/B>1$ and
$\Gamma=x_0+A^{-1}\sum_{i\ge0}c_ir^{-i}$. The exact real identity is
$x_m+e_m=\Gamma r^m$, with $e_m$ uniformly bounded and positive.
No real convergence assertion bounds the original integer source.

At $b\ge a-1$, let $T=(c_{j-k})$ have $\kappa$ rows and $a+1$
columns, indexed as in
[[theory/models_computation/burst_compression/L11438_integer_span_consumer/_index|the span consumer]]. For a
kernel vector $Q$, cancellation of the offset word propagates the integer
form $X_j=\sum Q_kx_{j-k}$ by $BX_{j+1}=AX_j$. Thus
$B^\kappa\mid X_{b+1}$. If

$$\|Q\|_1\Gamma r^{b+1}<B^\kappa,$$

that form and all the next $\kappa$ forms vanish. When the priced
vectors span the rational kernel, the $(\kappa+1)$ by $a$ adjacent
digit matrix $D$ must have rank at most $\operatorname{rank}T$.
Rank increase and a source threshold tending to infinity would therefore
exclude any fixed positive source. The required span concerns all rational
directions; one short vector, a determinant mean, or one odd vector is
not enough for this consumer.

The strongest naive supplier, a paid span for every window, is false.
[[theory/models_computation/burst_compression/L11440_periodic_last_span_obstruction/_index|Periodic folding]]
exposes a single expensive direction exactly. At $\kappa=300,a=450$
one period of length 301 has last spanning norm above $2^{829}$,
against the $\Gamma=1$ budget below $2^{824}$. This is a primitive
kernel lower bound, not an algorithm failing to find a basis. Three larger
retained periods give the same obstruction.

That failure does not invalidate a repeat alternative.
[[theory/models_computation/burst_compression/L11439_repetition_source_bounds/_index|Equal future blocks]]
force $B^\kappa\mid x_m-x_{m'}$. Positivity and strict increase make
the difference nonzero, so the same word is excluded when early repeats
supply unbounded source thresholds. Each fixed periodic word is covered.
For a second test, changing bit 225 of the exact length-750 counterexample
removes all its contained displacement-301 repeats and yields a certified
full span of maximum $\ell^1$ norm 29312, far below the original budget.
This proves that particular repair, not a quantitative general coupling
between repetition and expensive directions.

The remaining proposal is precise: for every fixed infinite digit word,
cofinally find either repeats whose bounds $B^\kappa/r^m$ tend to infinity,
or rank-increasing windows whose last-span thresholds
$B^\kappa/(\lambda_{\rm span}r^{b+1})$ tend to infinity. It is open.
The periodic family changes its word with the order and does not refute
this cofinal statement. A proof must account for almost-periodic and
high-complexity words as well as the two tested extremes.

A one-vector real selector has a separate obstruction. If the actual
degree $d$ is at least $\kappa$, elementary rational evaluation only gives
$|Q(B/A)|\ge A^{-d}$ when it is nonzero. The size-admissible tail
threshold is at least $\|Q\|_1^2e_{\max}A^{-\kappa}$.
There is no positive leading margin from that bound. This does not rule
out lower-degree vectors or stronger arithmetic information. The span
consumer avoids requiring such a real lower bound.

For the middle language, the original integrality condition also reads:
iterate $f(x)=x+\lfloor x/8\rfloor+1$, requiring every iterate to lie
in $8\mathbb Z+\{1,3\}$. The corresponding offsets are seven and five.
A fixed positive orbit satisfying that condition is still not excluded
without the missing cofinal input.

## Mixed bounded schedules

For the guarded no-33 variables, each type has
$b_{j+1}=3^{2m_j+3}b_j/2^{3m_j+4}-1$, with its exact even tail.
The repeat result applies to every bounded schedule, excluding those
with sufficiently small first-repeat function. It leaves arbitrary
high-repetition bounded schedules open.

A direct attempt to align shifted type words fails on a retained
100-type word in $\{1,2\}$: at $a=60,\kappa=40$, all 61 column
signatures are distinct. An annihilator required to cancel within each
signature class is then zero. This refutes that proposed alignment step,
not every variable-multiplier method.

Pairing $(1,2)$ and $(2,1)$ repairs the step on a proper sublanguage.
Both block multipliers are $A/B=3^{12}/2^{17}$, with offsets
$-411008$ and $-379904$. Dividing the digit matrix by their common
factor 128 preserves its kernel, rank and homogeneous zero equations,
but does not permit division of the orbit identity or its offsets.
The signed-alphabet form of the span consumer applies with the full
source constant $|\Gamma|+\sup|e_m|$.

The evidence builds finite positive realizers for Thue--Morse pairs at
$(a,\kappa)=(24,16),(60,40)$, checks every intermediate valuation and
all integer propagation equations. Their sources have 716 and 1736 bits;
they do not contradict a fixed-source consumer. Acquiring this paired
sublanguage from every mixed bounded schedule remains open.

## Controls

For signed-three cycles the composite centered source is zero and a
periodic digit word supplies no rank increase. The positive five-map
cycles have contracting composite multipliers. These are exact reasons
the consumers do not exclude them. The fixed positive ordinary integer,
not a formal digit word or a varying finite realizer, supplies both the
nonzero repeat separation and the integer size-versus-divisibility step.
