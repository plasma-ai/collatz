---
name: research/g0_cycles/integer_cycle_divisibility/spacing_limits
title: "Spacing, cell orientation, and the missing integer supplier"
desc: "Canonical near/far cells, exact rational counterexamples to spacing-only exclusion, and the precise scope of Fourier magnitude obstructions."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T20:24:14Z
---

# Spacing, cell orientation, and the missing integer supplier

***

The [[research/g0_cycles/integer_cycle_divisibility/_index|whole-cycle sketch]]
still lacks positive integer rigidity in both its near and far classes.
The statements below identify useful necessary conditions and exact failures
of proposed ways to make them sufficient. All new results have author
standing only. No uniform cycle exclusion follows.

## A canonical sign choice

Write (A,K)=g(a,k), gcd(a,k)=1, k>=2, and alpha=log_2(3). Let
ah_0-ku_0=1 with 1<=h_0<k.
[[theory/g0_cycles/L1104_near_cell_upper_approximation/_index|L1104 proves]]
that u_0/h_0<alpha exactly when no fraction p/q with q<=k lies strictly
between alpha and a/k. This is the one-sided best-upper-approximation
criterion, often described by upper semiconvergents. It is an exact
classification, not a finiteness theorem.

The other choices are h_t=h_0+tk,u_t=u_0+ta for 0<=t<g. Their ratios
increase, so near choices form an initial segment. A noncoprime cell may
admit both near and far choices. Taking the least positive h_0 gives a
disjoint canonical partition; a larger far choice can still give an
additional bound in a canonically near cell.

For a positive rational unit-source cycle, multiplication of its odd
recurrences gives

    A ln 2-K ln 3=sum_i ln(1+1/(3y_i))<K/(3 y_min).

In a canonically far cell the least-choice bound from
[[theory/g0_cycles/L1098_near_far_cycle_dichotomy/_index|L1098]] becomes
`y_min<k h_0/(3 ln 2)<k^2/(3 ln 2)`. This uses no integrality.
Also `0<a/k-alpha<1/(3y_min ln 2)`. The standard Legendre approximation
criterion therefore localizes a/k to an upper convergent if
`y_min>=2k^2/(3 ln 2)`. This is the same continued-fraction criterion used
after the small-m estimate in
[[../library/simons_2005_no_two_cycles/_index|Simons's Lemma 5]]; it is a
classical localization observation, not a new exclusion input.

The original integer exclusions on the two canonical classes remain gaps
R and F. They are restrictions of L526 whose conjunction is equivalent to
the remaining target. Neither restriction is proved strictly weaker by the
absence of a known converse, and neither has a certified weaker-keystone
standing.

## What two-sided spacing actually proves

For distinct states x_j,x_l in an integer cycle, suppose r subsequent
parity symbols agree, and the preceding common parity block has r' symbols,
o of them odd. Subtracting the two forward compositions shows
`2^r | (x_j-x_l)`: their common coefficient is odd. Subtracting the
backward compositions shows `3^o | (x_j-x_l)`. Thus

    x_j-x_l is a nonzero multiple of 2^r 3^o,
    abs(x_j-x_l)>=2^r 3^o.                              (S)

The two congruences hold in the corresponding localized rational ring for
every actual rational cycle. If its reduced denominator is D, the real
bound supplied by that calculation is only `2^r 3^o/D`. Requiring the
stronger real bound (S) does not restore denominator one.

[[theory/g0_cycles/L1105_far_cycle_spacing_counterexample/_index|L1105
gives a primitive positive far cycle at (A,K)=(73,46)]] with reduced
denominator `D=581794846086789331463` and all 2628 pair ratios at least

    667536653470799287211/D > 1.

Its minimum is `22475745860862630277721/D>38`, and its least Bezout
choice is (29,46), with 2^46>3^29. The actual predecessor of the minimum
y is 2y, its next two parity symbols are 11, and every odd run of length p
starts at a value at least 2^p-1. In particular, its longest odd run has
length seven. These size consequences of positive integrality also pass.

The minimum satisfies every contracting-prefix fixed-point ordering. If a
prefix map is `(3^o x+c)/2^r` with 2^r>3^o, minimality gives
`y<=c/(2^r-3^o)`, with equality for the full word. In this witness the
full word is the only contracting prefix when based at the minimum.
These return and ordering facts do not force a second close state.

A second retained witness at (100,63), with minimum greater than 85,
passes every pair involving its minimum but fails a pair away from it.
Its exact values and word are in the `far_minimum_partner` asset. It
separates the minimum-partner proposal from the all-pairs repair; L1105
then refutes the latter as well.

The exact refuted supplier is: positivity, actual unit-source periodicity,
a far cell, and all real bounds (S) force a contradiction. The witnesses
satisfy every one of those hypotheses. They do not satisfy denominator
one, so they do not refute F itself or an argument that retains additional
integer arithmetic after deriving (S).

## The transform needs its actual source word

The positive near transform from L1090 satisfies

    2^c_i x_(i+1)=3x_i+b_i,       c_i=C_(i+1)-C_i.

The b_i vary and can be zero or negative. The coordinates are not shown
to be a new unit-source Collatz orbit. Matching their parities therefore
does not justify applying (S) to them.

There is a valid source-aware replacement. Match the full labels (c_i,b_i).
If a common forward block has total exponent s and a common backward
block has t transitions, an integral difference is divisible by 2^s*3^t.
The proof again subtracts identical affine compositions. Only equality of
the full sources makes their inhomogeneous terms cancel.

This remains insufficient at a fixed anchor. Normalize the transform by
the gcd of all its integer coefficient entries, so no common coefficient
factor artificially enlarges its spacing. A retained (27,17) word passes
all 136 source-aware pair tests after this normalization, although its
original point fails (S). More strongly,
[[theory/g0_cycles/L1106_near_joint_spacing_counterexample/_index|L1106
gives a (65,41) word passing both systems at its specified anchor]]. Its
denominator is `D=22131145802542991`; its original spacing minimum is
`30149887099957285/D>1`, and its primitive transformed minimum is
`37253987557717308/D>1`. All 820 transformed pairs are checked, including
six with nonempty matching source contexts.

The anchor qualification matters for this particular witness. Of its 41
odd anchors, only two pass the transformed tests. The minimum across all
anchors is `8316894255140195/D<1`, so it does not refute the all-anchor
supplier. The supplier is nevertheless false:
[[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/_index|a
primitive (27,17) word]] passes the original tests and every primitive
source-aware transformed test at all 17 odd anchors. Its full reduced
conductor is `D=5077565`, with original and transformed minimum ratios
`6381803/D>1` and `6056393/D>1`.

[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/_index|A
different (65,41) word]] also passes every anchor for the transforms
`(1-M^j)v`, after primitive integer-coefficient normalization, for every
`j=1,...,40`. Each anchor at `j=1` has at least four pairs with nonempty
matched source contexts. This refutes that finite power strengthening;
it makes no assertion about all positive powers. Scalar powers require
merging coincident coefficient columns before normalization.

[[theory/g0_cycles/L1108_primitive_anchor_gauge/_index|The anchor gauge
identity]] describes the exact coupling between the primitive transforms,
without preserving every valuation of pair differences or establishing
an arithmetic impossibility theorem. The
[[research/g0_cycles/all_anchor_near_spacing/_index|all-anchor analysis]]
retains both actual positive, source-one rational counterwords and their
full conductors. Original integer membership remains a separate
requirement; no smaller admissible integer word or terminating order
follows from these real spacing bounds.

## The precise Fourier obstruction

For a nonempty finite residue family F modulo Delta, let N=|F|,
`S(t)=sum_(w in F) exp(2 pi i t rho(w)/Delta)`, and let E count
ordered residue collisions. Parseval and `|S(t)|<=N` give

    sum_(t!=0)|S(t)| >= (Delta E-N^2)/N >= Delta-N.

Consequently the direct triangle certificate
`(N+sum_(t!=0)|S(t)|)/Delta` cannot fall below one. An arbitrary
translation of all residues preserves the magnitudes and can place a
residue at zero. These are valid limitations when no additional structure
of the family is used.

They do not prohibit every magnitude-based certificate for genuine words.
[[theory/g0_cycles/L1107_rotation_magnitude_certificate/_index|L1107
uses rotation structure]]: a rotation-closed family of primitive length-A
words has N_0 divisible by A, and E<A^2 forces N_0=0. The five rotations
of 11010 have residue list (3,2,3,4,1) modulo 5 and E=7. Translating by
-3 gives (0,4,0,1,3), with the same magnitudes and two zero residues; that
translated family fails the required rotation multiplicity. The offset
change 3x+1 to 3x+d scales rho by d rather than translating rho by a
constant.

No uniform counting supplier is thereby obtained. For a single primitive
necklace with both parity symbols, E=A^2 if and only if every residue is
zero. The strict bound E<A^2 is then equivalent to the original
nonintegrality. A bound proved by a separate mechanism, or useful control
of a larger rotation-closed family, is still missing. The broad prohibition
on Fourier magnitudes is false; the narrower below-one triangle obstruction
does not close that open route.

The unchanged threshold also cannot hold for a complete large cell.
Diagonal collisions give `E>=N`; a rotation-closed family of r primitive
necklaces has `N=Ar`, so `E<A^2` requires `r<A`. At (27,17), the complete
family has 312455 primitive necklaces and `N=8436285>27^2`.
[[research/g0_cycles/all_anchor_near_spacing/analysis|The all-anchor
analysis]] gives this exact diagonal obstruction. Smaller packets or a
stronger multiplicity estimate require a separate counting argument.

## Other transports and the remaining complement

At a Bezout cut, a window of u steps with h odd steps always exists: its
cyclic window count has mean h-g/A between h-1 and h, and changes by at
most one. Splice this window with its complement, writing their carries
c_1,c_2 and conductors `Delta_L=2^u-3^h`,
`Delta_R=2^(A-u)-3^(K-h)`. In a near choice put
`p_1=c_1/abs(Delta_L)`, `p_2=c_2/Delta_R`,
`beta=3^(K-h)abs(Delta_L)`, `alpha=2^u Delta_R`. Then

    n=(beta p_1+alpha p_2)/(alpha-beta),
    m-n=(abs(Delta_L)n+c_1)/2^u.

The second formula is the existing transformed difference, up to the
endpoint powers of two. Indeed write n=2^r y_j and m=2^s y_i by stripping
their remaining even steps; the odd-to-odd arc has length
ell=u-r+s and m-n=2^s[y_i-2^(u-ell)y_j]. It adds no congruence.
The point -p_1 is the negative parent-cycle point,
so p_1 is a 3x-1 rational point; the 3/2 parent gives exactly 5,7,10.
This is where the signed integer control enters the splicing identity.

Reversing a word does not preserve its conductor gcd: at A=30,K=6,
q=(0,4,10,18,19,27), Delta=1073741095 and the original and reversed
numerators are 138179075 and 642392012, with conductor gcds 5 and 1.
This refutes gcd preservation, not the implication from an integral
original word to an integral reversed word, which remains unproved.
Power-sum
identities alone hold for rational points. Folding a near-family conductor
using `sigma=2^u 3^(-h)` modulo a conductor prime reduces powers of sigma
but retains the same full-conductor remainder nonvanishing obligation.
None supplies word transport or a decreasing integer order.

A Hausdorff-dimension bound also needs an arithmetic exception theorem
before it could exclude positive integers. A countable family has dimension
zero, and can lie entirely in an exceptional set of dimension zero. The
periodic rational points themselves are countable. A proposed connection
with ternary digit avoidance has no such exception classification here.

The exact remaining complement is the fixed-conductor residual's
unconstructed continuation and the lack of unit-offset word transport
under modulus exchange. The spacing failures sharpen what can be discarded
from integrality; they do not create that continuation. No concrete
replacement supplier is in view. The near and far integer exclusions remain
open, without an assumed global basin identity.

## Evidence and controls

From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/integer_cycle_divisibility/evidence/main.py --section spacing
```

The exact assets are independently replayed from their words, without
re-running their discovery searches. The check covers all listed pairs,
primitive coefficient clearing, every odd anchor for the (65,41) witness,
actual minimum ordering for (73,46), and the Fourier autocorrelation data.
The standard-library helper uses explicit guards that remain active under
optimization; the public entry point uses the shared Checker.

The 3x-1 cycles through 5 and 17, the negative 3x+1 cycles through -1,
-5 and -17, and the 5x+1 cycles through 13 and 17 are retained. The spacing
proof holds for them, replacing 3 by 5 where appropriate. None is excluded.
Orientation enters the near/far comparison and positivity of the same point;
the real spacing bounds themselves do not distinguish the offset sign.
