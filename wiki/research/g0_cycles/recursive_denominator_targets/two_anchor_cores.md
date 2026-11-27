---
name: research/g0_cycles/recursive_denominator_targets/two_anchor_cores
desc: "Nonbinary two-anchor cores, compatible short and long runs, and the remaining complete-source selector."
tags: []
sources: []
created: 2026-10-28T08:26:05Z
updated: 2026-10-28T10:08:14Z
---

# research/g0_cycles/recursive_denominator_targets/two_anchor_cores

***

[[theory/g0_cycles/L9050_two_anchor_long_run_descent/_index|The two-anchor substitution]]
gives a nonbinary same-total target for every cyclic concatenation of
1^r 2^n with r,n>=14. Both lengths are independently unbounded; their
greatest common divisors are unrestricted. The common affine coefficients
have denominators supported on two and three, so complete ordinary closure
transfers. This supplies a cofinal source language in the binary supplier
link, without supplying arbitrary binary sources or the nonbinary supplier.

## Constructing a core instead of enumerating two words

Seek positive words V,W and C,L>=1 such that

    T_W composed with f_2^(-L) composed with T_V = f_1^C,
    K_V+K_W=C+L,    A_V+A_W=C+2L.

Choose W and C. Put y=f_1^(-C)(T_W(1)), and follow its exact rational
3x+1 trajectory. If it reaches 1 along V, and the displayed counts hold,
then T_V composed with f_1^(-C) composed with T_W has the slope of
f_2^L and fixes 1. It therefore equals f_2^L as an affine map, proving
the desired core identity. A path reaching 1 without the count equalities
does not give a core. Finite trajectory computation requires no assertion
that all rational or positive integer trajectories converge.

With W=(1,1,2,1,1,1,1,1,1,1,1,2), C=14 and the explicit V in L9050,
the exact counts give L=14. In particular, the assertion that every closed
chain of cores anchored at -1 and 1 is binary is false. Bounded searches
in which both words have small total exponent can miss such a core: here
W has total fourteen and V total twenty-eight.

## What the construction changes

The common maps are a(x)=(614269/16384)(x+1)-1 and
b(x)=1+(614269/531441)(x-1). Arbitrarily long ones pass through a and
arbitrarily long twos through b. The finite transition words V and W
join the anchors, saving four blocks per source block. This is a
literal positive target, with the original closing divisor and primitive
rank retained. It does not require an affine parsing of the whole source
from a preassigned bounded return alphabet.

The separate full-gcd formula is
gcd(N(t),Delta)=g gcd(614269,Delta/g). Thus this is a full ordinary
transfer, not unconditional exact gcd preservation on rational sources.
No assumption that the target stays binary is used in the least-rank
consequence.

## Compatible short and long runs

[[theory/g0_cycles/L9051_short_long_compatible_descent/_index|A compatible
three-state construction]] uses b_s(x)=1+(4338091/3^s)(x-1),
s in {12,13,14}. Its constant state 13 covers arbitrary cyclic mixtures
of r=1,2,3 and every r>=21. The two-run thresholds are 15,15,13
for the first three lengths and 53 for r>=21. Thus a single full
identity handles short and unbounded one-runs together, without an
ordering restriction on that sublanguage.

The multiplier can be synthesized by imposing the short-run conditions
first. For a candidate b, follow the virtual starting values
b(f_1^(-r)(1)) for r=1,2 and retain a return to one only when its
length and exponent sum permit the same source cell. Independently
follow b(-1) toward -1 to obtain an anchor transition W. A second
finite return then supplies V and a free one-run. Both affine
coefficients and all word counts must be certified after this discovery
calculation; reaching an endpoint alone is insufficient.

For the resulting map, r=4 has a two-division discrepancy in a fixed
state. Changing the denominator state from 13 to 14 repairs the local
count: an edge keeps the exponent sum and changes the odd length by
s-s'. The change cancels when a following r=1 or r=2 returns to 13.
A further state 12 permits r=5 followed by any number of r=3 blocks
and then r=2. The eleven finite edge certificates and one infinite
edge give the full closed-path theorem. Intermediate counts are
retained explicitly, and the graph resets ensure closure on the
original primitive turn, without repeating a source to close states.

The unresolved binary link is arbitrary compatibility, including short
two-runs and missing placements of short one-runs. A union of languages
carrying different affine multipliers does not automatically carry a
common substitution.
Source-conditioned full-divisor recursions and the positive coupled
quotients in [source_quotients](source_quotients.md) remain alternatives.
Neither a fixed-map failure nor a rational counterexample settles that
ordinary selector.

## Complete test within one boundary-map class

[[theory/g0_cycles/L9052_finite_boundary_coset/_index|The finite boundary-coset theorem]]
fixes one complete binary source, one positive integer p coprime to six,
and maps b(x)=1+p 2^u 3^(-s)(x-1) at every one/two block boundary.
It exhausts all positive literal pieces giving a closed affine identity
in one source turn. Moving leading target twos to the preceding piece
normalizes u to0 or1. At a block with r ones and preceding nprev twos,
the complete source supplies the finite bound1-r<=s<=nprev. The
target length cannot exceed the original K, so every virtual return
search is finite without a convergence assumption.

For runs(1,17),(14,20), all42 normalized initial states fail at
p=614269; p=93997 supplies a strict identity on that same source.
For runs(1,15),(22,53),(2,15),(4,14),(3,13), all28 states fail at
p=4338091. Thus merely enlarging the displayed state set cannot
repair those words within the fixed multiplier and anchor hypotheses.
Different multipliers, other cuts or anchors, and direct full-divisor
recursions remain outside this obstruction. The common-map language
and the explicit three-state repairs above survive the complete test.

This provides a source-level rejection test for synthesis: require a
candidate multiplier to support each entire obstructing source, as well
as its short-run and two-anchor equations. The synthesis of the
compatible short/long construction gives a successful first test of
the short-conditioned method; arbitrary-source synthesis remains open.

## Additional compatible cores

[[theory/g0_cycles/L9053_compatible_boundary_substitutions/_index|Two further
compatible families]] retain useful short-run and state bridges.
The map b(x)=1+(121/81)(x-1) supports every one-run length1,...,6
at n>=4. The length-six core1112222111 is binary and neutral;
the first five lengths are strict. Consequently arbitrary mixtures
containing at least one of the shorter lengths descend. Filtering
only nonbinary single-block cores would incorrectly discard the
neutral bridge. The complete identity is81N(t)=121N(w)-40D.

The maps b_i(x)=1+(2^i 614269/3^12)(x-1), i=0,1, support the ten
finite edges in that proof and all r>=14 from state0 at n>=14.
Short r=1,3 end at state1, and r=2 returns to0; other permitted
lengths need state0. Per-edge exponent-sum changes i-j telescope
around the complete source. This gives a restricted short/long
grammar without identifying different smooth slope classes.

## Limits of the anchor argument

No universal pass-through normal form for arbitrary recursive targets
is proved here. Separating exponential coefficients can identify an
anchor within a specified segmented ansatz; it does not establish
that every target admits that segmentation. The assertion that all
closed two-anchor cores are binary is false by the explicit cores above.
Neither assertion can be used to force a change of frame.

A singular-denominator class argument is conditional on the actual
anchors and intervening source word. For example a B-anchor with
prime denominator q not dividing6 may force a two-run phase through
the order of3/4 modulo q. It does not apply to every positive word
between anchors: the formula f_2^d(-1)=1-2(3/4)^d pertains to a
two-run, not an arbitrary mixed word. Complete ordinary-source
admission must still be checked.
