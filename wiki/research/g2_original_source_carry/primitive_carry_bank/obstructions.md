---
name: research/g2_original_source_carry/primitive_carry_bank/obstructions
title: "Exact obstructions and source-conditioned repairs"
desc: "Counterexamples distinguish finite atlas limits, rational shadows, original-dependent budgets and complete source coverage."
tags: []
sources: []
created: 2026-10-28T18:25:55Z
updated: 2026-10-28T18:25:55Z
---

# Exact obstructions and source-conditioned repairs

***

## A balanced exit outside a finite count search

The 73/81 deep entry $1^7\mapsto1111100$ adds two even letters. The exact
exit $0^8I^2\mapsto00001111100100$ removes two. It disproves an all-suffix
positive even-deficit rule, while leaving a finite shorter-suffix search
unchallenged. The resulting whole language is
[[theory/g2_divergence/L4920_balanced_deep_original_transducers/_index|L4920]].
It does not supply a return on a single even gap.

For $Z_k(z)=kz$, $k=73/729$ or $119/2187$, there is **no** exit on $0I^j$
into any positive-slope state fixing $-4$, for any $j\ge0$. The input pole
$-9$ reaches $-4$ under $0I^j$. Its source image is $-9k$, an odd 2-adic
integer, whose first literal step is $(1-9k)/2>0$. Both positive ternary
branches preserve positivity, so it cannot reach $-4$. An alleged affine
identity with integral endpoints would force that very literal word at
the rational pole. This obstruction concerns these states and this suffix;
other centres and other original sources remain available.

The positive-centre repair is

$$
C_{73/1152}F_0=F_{01100011}Z_{73/729},\qquad
C_\gamma(z)=2+\gamma(z+4),\quad
C_{2\gamma/3}F_I=F_{10}C_\gamma.
$$

[[theory/g2_divergence/L4922_positive_centre_original_run_budget/_index|L4922]]
gives its complete original guard and its local cost bound. After a later
non-I return, the transported poles are $q'=F_{1^e0}(-4)$ and
$c'=F_v(2)$ for the actual source word $v$. They cannot be silently reset.
Their individual dyadic denominators need not be charged:
[[theory/g2_divergence/L4923_primitive_relative_carry_criterion/_index|primitive cancellation]]
leaves exactly the reduced slope denominator. The remaining carry bound
is unknown, not refuted by the valuation reset.

## Smooth slopes do not imply a rational common future

Take $u=11100$, $v=10110$ and $\phi(z)=3z/8+5$. Their deposits are 24 and
34, and $(3/8)24+(32-27)5=34$, so $\phi F_u=F_v\phi$.
The two disjoint literal rational cycles are

$$
24/5,36/5,54/5,81/5,43/5
$$

and

$$
34/5,51/5,28/5,42/5,63/5.
$$

This refutes a universal algebraic classification that every same-count
smooth-slope tile is a join. It does not exhibit two disjoint positive
integer orbits: long positive integer lifts of these words may later join.
Nor does it refute a theorem restricted to another stated family of centres.

More generally, for a primitive offered affine state $(Az+B)/N$, the
integrality congruence is soluble exactly when $\gcd(A,N)$ divides $B$.
Primitivity then forces $\gcd(A,N)=1$. Having only 2 and 3 in the separate
denominators does not itself provide a soluble guard. Every retained
ordinary source has an explicit binary and ternary guard.

## Two repairs that do not close the unrestricted atlas

The 631/1024 acquisition of
[[theory/g2_divergence/L4694_word_determined_original_acquisition/_index|L4694]]
already gives

$$
T^{10}(m)+5=\frac{631}{1024}(T^{20}(n)+5).
$$

Advancing that **same source** by $I^2$ gives slope $51111/65536$ at source
clock 16 on the existing entrance guard. Advancing by $I^3$ gives
$459999/524288$ at source clock 19 with one additional input bit of
precision, for example an extra $I$ in the original entrance. This is an
available clock change, not an open acquisition. Arbitrary subsequent
continuation remains open.

A state $-4+\frac{73}{81\,2^c}(z+4)$ with $c\ge1$ is not integral at a
cut directly before input bit 0: then $z$ and $z+4$ are odd, so its binary
denominator cannot cancel. A halving-state repair at that cut must group
transitions or change state. This does not exclude another guarded atlas.

## What the power witnesses actually refute

On the fixed-original depth-three fixture in [the bank tests](bank_tests.md),
the final values satisfy $(X+4)^3>2^{1316}Y^4$. Its last actual source
block 0001 has deposit seven and violates the specific L4922 relative-cost
constant $20/3$ when that constant is extended through arbitrary later
excursions. This does not refute every possible uniform constant, and still
less a constant depending on the original under the complete J9-minimum
premise. The same fixture has maximal primitive relative carry and relative
deposit below $2^{-725}$. Thus the failed pointwise power demand is much
stronger than the exact completion criterion on this finite instance.

Negative periodic shadows are not positive divergent originals. Increasing
finite lifts are different originals. Neither supplies a counterexample to
the fixed-original minimum-conditioned envelope. The repaired proof sketch
therefore attacks the primitive carry directly, with acquisition and full-D
coverage stated as separate gaps.
