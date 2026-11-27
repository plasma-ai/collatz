---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/temporal_filters
title: Integer temporal filters and the remaining future-language condition
desc: "An explicit source-first contraction has a branching domain but does not cover retained minima; full integral image equality retains the ordinary prefix price, and annihilator tuning does not repair an entire future."
tags: []
sources: []
created: 2026-10-27T23:45:00Z
updated: 2026-10-27T23:45:00Z
---

# Integer temporal filters and the remaining future-language condition

***

Use P=243,Q=128,D=115,lambda=P/Q and the original class107.
For one actual integer future y_n with binary digits s_n, an
integer polynomial H gives Y_n=sum h_i y_(n+i) and
t_n=sum h_i s_(n+i). This pays integrality on the same source and
gives QY_(n+1)=PY_n-Dt_n.
[[theory/g2_divergence/L4574_integral_temporal_binary_descent/_index|L4574]]
proves that H(1)=1,0<H(lambda)<1/2 and an entirely binary output
give a smaller positive original integer with an infinite future.
The last hypothesis is a substantive language condition.

## An explicit nonperiodic domain with full source content

For H=2-X the slope13/128 is positive and contracting, but
2s_n-s_(n+1) is binary for all n exactly when the input is constant.
The two constant infinite tapes represent0 and1, not an original
positive integer. A bounded original-class carry correction does
not help: for ratio13/128 the only original-compatible carries in
[-128,13] are0 and-115, while changing Y by115k changes the carry
by128*115k, outside this interval for k nonzero.

The degree-eight polynomial

```text
H=-1-X^2+X^4+X^5+X^6+X^7-X^8,
H(lambda)=804341908383071/72057594037927936
```

has a branching component, explicitly constructed in L4574. The
full graph on eight-bit states has one branching recurrent component,
with16 states and18 edges, and other recurrent components that are
cycles of sizes1,7,4,7,1. Any integer y>=2 in the infinite filter
language must eventually remain in the branching component: an
eventually periodic tape has equal rational real and 2-adic seed
values in[0,1], so cannot be that integer.

Thue--Morse branch choices at4,12,32 visits give the following exact
finite lifts. Each row uses one ordinary input and one ordinary
output throughout; the code reconstructs their actual integers.

| Legal input letters | Legal output letters | Input bit height | Output bit height |
| ---: | ---: | ---: | ---: |
| 38 | 30 | 272 | 265 |
| 99 | 91 | 699 | 692 |
| 253 | 245 | 1776 | 1769 |

The native coordinates are z=x+1=(36y-172)/115. For initial state
42=00101010 the full identity is

```text
804341908383071 z-95150229624052772=128^8 z'>0,
gcd(804341908383071,95150229624052772)=1.
```

All16 branch initial states have complete content one. The tests
also subtract actual output residues at1,4,8,24 macros and charge
the entire resulting gcd. Their evaluations remain nonzero on the
same indices as their stated precision. At38 residue macros in
the first fixture the ordinary residue is already the whole z',
and the primitive pair is(1,-z), with evaluation zero. This is an
ordinary residue identity; it does not assert38 legal output macros
from a fixture with only30 known legal output letters. The proposed
consumer is minimum descent, not unbounded primitive surplus.

## Iteration and coverage repairs

The branching output language contains000001110, on which H gives3.
Thus H does not act again uniformly on its own output language.
The repair using a different integer sum-one filter G was checked
exactly for degrees1 through19. For n coefficients, take the sum-one
row and n-1 independent output-word rows, yielding an invertible
matrix. The binary values on those n-1 rows determine G exactly.
Enumerate all2^(n-1) assignments, invert over the rationals, require
integrality, and check every allowed output word. This has no
coefficient bound. In all19 cases the only feasible filters are
the n coordinate projections. Fractional filters do not evade the
failure: clearing denominators loses the binary-output requirement.
Higher degrees and maps on a proper sublanguage remain unclassified.

The retained exact source minima with46 and48 legal letters have
words

```text
0101001110001000000110110000110111101011100000
001100111100010100010101011100100110011110111010
```

H gives a smaller positive original integer from each, but its
digit at index2 is3 in both cases. Automatic initial guards do not
cover even these actual finite minima. This does not refute a new
theorem about a persistent infinite minimum, which is the missing
restriction.

There is an all-degree symbolic limitation. On a disjunctive input,
every finite binary word occurs, so a finite integer linear filter
that is binary everywhere is binary on its entire coefficient cube.
Selecting the negative coordinates and the positive coordinates
shows that every coefficient is nonnegative and their sum is at
most one. Under sum one the filter is a projection. With an integer
constant term, the same max-minus-min argument gives sum |h_i|<=1,
allowing constants or signed projections with the corresponding
offset, but no nonzero contracting real slope. No theorem that a
least integer source is nondisjunctive is supplied.

## Source annihilation tunes a point, not a legal future

The exact polynomial

```text
Z(X)=(QX-P)(X-1)=243-371X+128X^2
```

obeys Z(lambda)=Z(1)=0 and
Z(shift)y_j=D(s_j-s_(j+1)). At the first input switch, adding an
integer multiple of X^j Z to H can tune its initial value to any
integer in the same original class without changing its real slope
or coefficient sum. The test tunes2-X to107 on the fixed38-letter
source. Its first filtered digit is107 modulo128, so the output
fails immediately. The pointwise tuning has no entire-future warrant.

More generally two filters with the same slope that both give full
binary original futures have the same growing real-shadow coefficient.
Their output difference is bounded in absolute value by one and
is a multiple of115, so it vanishes. Initial annihilator freedom
cannot independently tune a complete legal output at that slope.

## The full source-dependent image and ordinary reconstruction

For L legal input letters and degree d=L-K, the integral map is

```text
h -> (c,Y,t_0,...,t_(K-1)),
c=sum h_i,       Y=sum h_i y_i,       t_j=sum h_i s_(i+j).
```

Its image necessarily lies in the lattice

```text
Y=107c mod115,
P^K Y-D sum_(j<K) t_j P^(K-1-j)Q^j=0 modQ^K.             (IP)
```

This lattice has index115 Q^K: for fixed c and digit vector there
is one Y residue at each coprime modulus115 and Q^K. On the retained
48-letter minimum, exact integral Hermite transforms show image
equality with(IP) for K=1,4,8,12,16,20,22,23. The containment is
the algebraic proof above; equality is certified by full rank and
the exact determinant115 Q^K, not rank alone.

For a finite test, choose the smaller original zero-prefix target

```text
M_K=Q^K*(107*(Q^K)^(-1) mod115).
```

The Hermite transforms construct integral coefficient vectors and
the full native pairs. These outputs have K zero letters and then
forbidden residues79,112,42,102,67,97,38,56, respectively. Their
complete primitive precision is below their log-height. These
representatives are not asserted to optimize height over all
scalars or representatives. The exact conclusion is that saturation
in these actual source images gives the ordinary prefix lattice;
it does not remove its entire source price.

For a fixed hypothetical infinite y, selecting a smaller positive
original target below y with arbitrarily long legal future would
solve the minimum problem by finite pigeonhole. Image equality,
rank, the initial guard and annihilator tuning provide no such
selection. This is the remaining mathematical input, not an
obstruction theorem against all source-dependent maps.

All calculations above rerun through the source-map selection of
the owning evidence entry point. They retain the changed multiplier,
full-digit zero-line and signed positive-cycle controls of the
weighted-completion family. No finite lift family is promoted to
one infinite ordinary orbit.
