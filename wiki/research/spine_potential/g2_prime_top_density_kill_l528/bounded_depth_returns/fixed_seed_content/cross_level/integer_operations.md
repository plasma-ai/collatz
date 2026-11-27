---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/integer_operations
title: Coalescent rewrites and integer additive relations
desc: |
  Exact integrality costs of local recoding, the late-prefix descent obstruction, and bounded-coefficient relations with a failed future propagation.
tags: []
sources: []
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T14:51:00Z
---

# Coalescent rewrites and integer additive relations

***

These tests seek an ordinary-integer operation on the same orbit, as an
alternative to the [return-selection height gap](return_selection.md).
They are author arguments and finite controls, not an exclusion of
divergent positive H2 orbits.

## Coalescent local rewrites

The words $100,001$ have equal length and odd count, with deposits
$6,9$. Replacing $100$ by $001$ at the source lowers $z_0$ by one
and preserves the endpoint: for example $z_0=6$ and $5$ merge this
way. After a prefix of length $t$ containing $r$ ones, the original
source displacement is

\[
\Delta=2^t/3^r. \tag{1}
\]

Any nonempty set of disjoint such replacements has strictly increasing
source odd counts. If $R$ is the largest count, the summand with
denominator $3^R$ is unique and its numerator is prime to three.
Thus the sum of their displacements has reduced denominator exactly
$3^R$. Additional disjoint unit swaps do not repair late integrality.
The evidence checks all thirty-one nonempty subsets of a five-site word.

A longer swap $10^f\mapsto0^f1$ has displacement

\[
\Delta=\frac{2^t(2^f-1)}{3^{r+1}}. \tag{2}
\]

This is integral exactly when $2\cdot3^r\mid f$: powers of two
have order $2\cdot3^r$ modulo $3^{r+1}$. The elementary valuation
$v_3(4^h-1)=1+v_3(h)$ proves that order. Thus the integrality
repair exists, but requires a long zero gap.

There is a complete obstruction to **late fixed-prefix** positive
descent. Two ordinary sources with the same first $t$ parity bits are
congruent modulo $2^t$, by the prefix affine identity with odd
multiplier. A distinct smaller shifted positive source $z'_0\ge2$
therefore requires

\[
2^t\le z_0-z'_0\le z_0-2. \tag{3}
\]

Once $2^t>z_0-2$, no later rewrite of any complexity can give such
a descent while preserving that prefix. The repaired displacement (2)
is a positive multiple of $2^t$ whenever integral, exactly paying
this cost. A global operation changing the early prefix is outside
(3), but no admissible future-preserving operation of that kind is
constructed here.

For multiplier $p$ and zero-deposit sign $\sigma$, the longer swap
has displacement
$\sigma2^t(p-2)(2^f-1)/p^{r+1}$. For $3x-1$ its sign reverses.
For $5x+1$, integrality requires $4\cdot5^r\mid f$, and the
integral shift is a multiple of three, preserving $z=3x+1$ modulo
three. The evidence checks these controls without inferring exclusion.

## Bounded-coefficient relations supplied by integrality

At the $j$th odd-step start let the shifted positive integer be $w_j$,
with $j=0,1,\ldots$. Zero steps decrease $z\ge2$, and odd steps
multiply it by $3/2$, so $w_j\le z_0(3/2)^j$. Among the first
$k$ values, a nontrivial $\{-1,0,1\}$ relation is forced whenever

\[
2^k>2z_0((3/2)^k-1)+1. \tag{4}
\]

There are $2^k$ subsets but only $\sum_{j<k}w_j+1$ integer
subset sums. Thus $O(\log z_0)$ odd starts suffice, irrespective
of their time gaps. Requiring equal cardinality gives the sufficient
bound with an additional factor $k+1$ on the right. Repeated values
may already give a two-term relation; divergence would make endpoints
distinct. This is an actual integer pigeonhole, not a formal-tape count.

For a relation at distinct cuts with coefficients $\epsilon_i$, let
$N$ be its largest supported cut. Pullback has first coefficient

\[
A=\sum_i\epsilon_i3^{O_i}2^{N-i}.
\]

Its largest-cut summand is the unique odd term, so $A$ is odd and
nonzero. Nevertheless evaluation of the relation is zero, forcing
$B=-Az_0$. The primitive pair is exactly $(1,-z_0)$ up to sign.
A formally nonzero coefficient pair does not prove nonzero evaluation.

Equal-cardinality relations propagate through a common future word,
because its affine deposit cancels. They need not propagate beyond
that word. On the actual shifted source $z_0=28$, the distinct odd
starts with signed cuts

\[
+20,-21,+23,-26,+27,+28,-30,-31
\]

give a balanced relation. Its shifted sums start
$0,0,294,-712,167,-722$. The original primitive form is $z-28$;
treating its zero evaluation as a certificate would give the spurious
surplus $31-\log_2 29\approx26.142$. At the first nonzero shift,
the fully normalized surplus is approximately $-1.41035$.
Two further retained relations also first fail at shift two.

The exact source, support and shifted sums are retained in
`evidence/assets/three_return_witnesses.json`; the entry point replays
the original histories and recomputes the primitive forms and precision.
Finite relations are proved to exist. Infinite future stability, or
a useful nonzero height bound at their first failure, remains open.
The counterexample refutes automatic propagation, not that stronger
divergence-conditioned input.

For $5x+1$, odd growth is $5/2$ instead. From shifted source $22$,
the third odd-start value is $70>22(3/2)^2$, so the ternary count in
(4) cannot be transferred. In $3x-1$, zero relations remain
compatible with its positive cycles. The additive count by itself
does not use the sign strongly enough to exclude those cycles.
