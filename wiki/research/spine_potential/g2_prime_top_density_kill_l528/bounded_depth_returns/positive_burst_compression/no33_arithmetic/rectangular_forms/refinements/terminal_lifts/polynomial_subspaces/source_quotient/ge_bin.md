---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/ge_bin
title: "The separate positive GE motif source target"
desc: "Arbitrary motif strings require a bounded-exponent supplier beyond the binary-ramp construction and beyond positive partitioning."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# The separate positive GE motif source target

***

For the shortcut map, let $\delta_j=1$ denote $1101110$ and
$\delta_j=0$ denote $1110110$. Their exact affine maps are
$(243x+287)/128$ and $(243x+251)/128$. An ordinary positive source
following infinitely many such motifs would satisfy

$$x_0=-\sum_{j\ge0}\frac{(251+36\delta_j)128^j}{243^{j+1}}
=-\frac{251}{115}-\frac4{27}F_\delta(128/243)\quad\text{in }\mathbb Q_2,
\qquad F_\delta(X)=\sum_{j\ge0}\delta_jX^j.$$

Such an orbit would diverge since its block multiplier is greater than
one and its offset is positive. All odd-run depths are at most three, and even points have depth zero. From any time, the score $3d_j-2j$ is at most $9-2j$ and its present value is nonnegative, so its maximum is attained within the next four steps. A time attaining that full future maximum is pd. Thus pd times recur with depth at most three, making this an explicit H2 class of the whole target. This uses the pd definition, not the open exclusion statement L527. The boundary $1101110\,1110110$
has consecutive depth-three bursts, so arbitrary motif strings are not
already covered by a no-33 or a growing-ramp restriction.

The finite prefix identity retains the original integer:

$$243^Nx_0+C_N=128^Nx_N,\quad
C_N=\sum_{j<N}(251+36\delta_j)128^j243^{N-1-j},$$

$$0<C_N\le\frac{287}{115}(243^N-128^N).$$

Its raw precision is $7N$ bits against denominator height
$5N\log_2 3+O(\log(x_0+1))$. Thus the raw margin is
$(7-5\log_2 3)N+O(1)<0$. A certificate at this denominator scale needs
more than $(5\log_2 3-7)N$ additional bits before other costs. This
does not prove impossibility of every primitive or auxiliary selector.
The ramp construction's quadratic budget is inapplicable to this linear
exponent schedule.

[[theory/models_computation/burst_compression/L4496_ge_positive_partition_obstruction/_index|L4496]]
proves the narrower and stronger obstruction actually needed for positive
compression: **every** partition of the original positive burst offsets
into at most $K$ groups, even interleaved groups, has fully primitive
product at least
$(5/(9x_*))^K(243/128)^N$, where $x_*=x_0/3^{v_3(x_0)}$.
Permuting or interleaving offsets is therefore a tested, false repair
of bounded positive grouping. Signed combinations and weighted auxiliary
coordinates are not ruled out and have no asserted price here.

## Exact remaining supplier

The open target is absence of a binary word with

$$F_\delta(128/243)=-\frac{27(115x+251)}{460},\qquad x\in\mathbb Z_{>0},$$

as a two-adic equality. A stronger sufficient input would say that every
rational two-adic value of this binary series has eventually periodic
digits. For such a word the real and two-adic sums are the same rational
expression; the real value is nonnegative, and the source formula forces
$x<0$. That proves only the consumer, not rational-source rigidity.

For rational $y_0$, the remainders
$y_{j+1}=(243/128)(y_j-\delta_j)$ have a fixed odd denominator after
the two-adic divisibility is used. Bounded real remainders would give a
finite state set and eventual periodicity. On the positive-source
progression above, however, these remainders are negative and grow in
absolute value. Assuming real boundedness would already assume the
missing exclusion. Positivity of the real series cannot identify an
arbitrary rational two-adic value with its real sum.

## Finite first tests and their scope

The evidence checks both affine maps and every intermediate parity for
all 510 motif prefixes of lengths one through eight. The least positive
residues at these lengths are
39, 4699, 244391, 16339547, 9634151591, 61570880603,
8920893012647 and 123449992893019. They are varying finite inputs,
not one infinite ordinary witness. The last endpoint need not be odd for the least residue. The checker also uses its lift by either zero or $128^N$ to make that endpoint odd, and verifies every parity again. Those lifted realizers have complete final even tails, as required by the grouped-product theorem. A purely periodic motif word has
rational source $-C_N/(243^N-128^N)<0$; an eventually periodic word
has the same negative conclusion by the rational-series argument.

All 18724 motif/contiguous-partition pairs through five motifs and all
67928 motif/arbitrary-partition pairs through four motifs are checked.
Of the latter, 65588 contain a noncontiguous group. The proof for all
lengths is the positive core and span-cover argument in L4496, not an
extrapolation of these cases. The source-rigidity supplier remains an
additional open target in the whole proof, with its complete denominator
deficit retained.
