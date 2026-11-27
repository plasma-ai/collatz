---
name: research/models_computation/source_arithmetic_tools/logarithms/inverse_filters
title: "Complete inverse prices and commuting-filter repairs"
desc: "A square-ideal obstruction and an exact filtered inverse separate source-pair height, image scalar, selected radius and the remaining cofinal metric."
tags: []
sources: []
created: 2026-10-30T01:06:39Z
updated: 2026-10-30T01:06:39Z
---

# Complete inverse prices and commuting-filter repairs

***

The target is the source-conditioned whole-image metric of
[[theory/models_computation/L11244_cofinal_useful_contact_families/metric|the useful contact family]],
or a weaker correctly priced primitive useful member. The full
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|cofinal construction]]
retains its independent complete mixed-quotient route. All new arguments
and finite tests below have author standing only.

[[theory/models_computation/L11246_periodic_inverse_square_ideal/_index|L11246 refutes the word-uniform first-power transfer]]
from primitive Hankel-pair height to the complete product inverse. The
periodic word with ones at 0,1,3 forces a square-ideal scalar in every
integer right inverse. Its counterexamples use different positive finite
originals and have a separately useful linear period row. They do not
refute the native cofinal metric on one unchanged source.

[[theory/models_computation/L11247_commuting_filter_inverse_bound/_index|L11247 supplies the complete filtered inverse repair]].
Unit Toeplitz filtering commutes with the contact shift and cancels exactly
from the actual integer family at a fixed selection. A selected filtered
column radius M bounds its whole payer by 4(K+1)M^K. A source-conditioned
cofinal M<=mu<128^2/243 would suffice; that stronger supplier is open and
does not replace the weaker whole-image target. For a sparse period with
at most h late defects it gives M<=(2w+h)^(3/2), hence coefficient base 64
when 2w+h<=16. Two initial copies of the period already give a cheaper
linear exclusion, so this restricted theorem adds no native termination
case.

## The actual direct source pair

Use the primitive actual-next-moment u,v and tau of
[[theory/models_computation/L11246_periodic_inverse_square_ideal/_proof|the fully normalized Hankel-Bézout identity]].

For F(X)=sum e_i X^(-i-1), let A_w be the polynomial part of wF. The moment
conditions give UF-A_U=O(X^(-N-1)) and VF-A_V=X^(-N)+O(X^(-N-1)). Hence

    A_U V-A_V U=1,
    A_u v-A_v u=tau.                                   (P1)

The last identity is polynomial: its Laurent expansion is1 before scaling,
and no positive powers occur. No common-root premise is assumed.

For any integer row w, the full endpoint identity is

    w(S)y_0=w(r)y_0+(R/q)A_w(r).

By (P1) the two affine source forms for u and v have nonzero cross
determinant (up to sign) R tau/q. Therefore they have no common source zero,
including at an unchanged positive ordinary source. The literal digit
contacts are N for u and N-1=J for v. The recurrence gives conductor q^N
and q^J respectively, with every endpoint retained.

For a degree-d_w row and its complete original polynomial
P_w(n)=36q^(d_w) w(Y(n)), let g_w be its entire coefficient content. Its
primitive precision is

    7(K_w+d_w)+2-v2(g_w),

and the sufficient strict original payer is

    9(y_0+1)r^(d_w)||w||_1 < q^(K_w) odd(g_w).          (P2)

`L11246_periodic_inverse_square_ideal/evidence/util/source_pairs.py` verifies all these identities, actual moment choices,
degrees, contents, primitive conductors and unchanged finite originals on
the 22 retained native, periodic and fixed ceiling cases. Both forms happen
to be useful in those samples; the proof claims only joint usefulness.
No native finite sample passes (P2). This finite domain tests the pair interface, independently of the reset and other consumer interfaces.

The repair is mathematically valid, but its useful height is still open.
A sufficient cofinal input is

    max{||u||_1,||v||_1} <= C(y_0) rho^J, rho<q/r.

A bound on their product at the same rate is stronger and also sufficient.
This is the direct uncompressed adjacent-approximant branch already related
to L11238, not a new acquisition theorem for substituted towers or a proof
that the complete quadratic inverse has the same price. Cofactor ceilings
still have J log J. The first-power unification has not been salvaged at
its claimed exponent.

The alternative squared-height estimate B<=c J^2(||u||_1||v||_1)^2 is not
refuted by L11246. As a first test, all22 retained reduced inverses satisfy
it with c=1 (`L11246_periodic_inverse_square_ideal/evidence/util/repair_tests.py`). It is unproved, and using it would halve
the allowed product-height exponent. At that reduced exponent the direct
pair already supplies a consumer, so it is not a reason to replace the
native metric target with a stronger task merely to keep this route alive.

## Congruence does not supply a new near-repeat gain

For two admissible native states a,b, their first k digits agree if and only
if a=b mod q^k. Forward subtraction proves one direction. For the other,
modulo q admissibility forces the digit uniquely (0 or1); subtract the
recurrences and divide by q, then induct. For centered b=2y+1 the same
statement pays the extra factor2 in its modulus. Partial binary precision
between7k and7(k+1) adds at most the six remaining bits; it does not acquire
another complete native digit.

Thus a common q-adic source prefix is the exact-repeat row
already priced. Moreover a two-slot centered row a X^i+b X^j annihilating
even one sign window forces |a|=|b|. Across a block it gives only an exact
or antipodal repeat. A claimed two-slot near-repeat correction with a new
contact gain is false. More slots with explicitly priced corrections remain
possible, but no such construction follows from a small source mismatch.

`L11246_periodic_inverse_square_ideal/evidence/util/source_pairs.py` checks4779 source-pair comparisons on the full retained
paths and256 nonzero-coefficient two-slot cancellation cases. These tests
check the elementary propositions, not an infinite-source recurrence rate.

## Late defects change the complete image

A flip at index 2d or 3d-4 leaves the actual primitive Hankel pair
unchanged but changes the full product image. The exact least scalars are:

| d | periodic | flip at 2d | flip at 3d-4 |
|---|---:|---:|---:|
| 7 | 36 | 4 | 12 |
| 13 | 25281 | 1 | 159 |
| 25 | 194686209 | 1 | 13953 |
| 41 | 41028521433201 | 1 | 6405351 |

The entire inverse still has to be paid. At d=13,25,41, the first-flip
selected determinants are 5912518,3877742261520 and
375114656783979735374, despite least image scalar one. Their complete
payers are 296721108,238878904977820 and26059739306093146590908.
All useful members' complete original prices are checked; none passes
the strict payer at those finite originals. These large selected payers
are not lower bounds on the best whole-image inverse.

## Exact rational filters beyond periodic prefixes

Let W=C C^t and

    Gamma_(a,b)=sum_(r=max(a,b))^(K-1) W_(r-a,r-b).

For f_0=1, the total squared column norm of f(S)C is f^t Gamma f.
The matrix Gamma is positive definite: because C has full row rank,
some column has nonzero constant term, and convolution with that column
is injective on the K filter coefficients. The unique rational minimizer
solves Gamma_(1:,1:)f_(1:)=-Gamma_(1:,0). Sorting column norm squares and
greedily taking independent columns minimizes the largest chosen norm
for this fixed filter: below the greedy threshold the available columns
cannot span, while the greedy selection does span at the threshold.

Minimizing total energy does not minimize this largest selected norm.
For the odd nonperiodic index-three word 0111011110 at J=3, the selected
radius increases from sqrt(6), which is below 5/2, to a value between
29/10 and 3, although total energy decreases. This is an exact retained
counterexample, not a numerical conjecture.

Sixteen exact mean-energy cases through J=48 include ten finite native
originals and six blocks of the unchanged ceiling-3/2 source 7. All
selected radii in this finite set lie below 128^2/243, but all ten native
selected primitive values fail the strict original price. The ceiling
control's actual threshold is 4/3, so the native comparison is not its
consumer. Exact filter coefficients, source words, full contents and
integer payers are retained in L11247's evidence assets.

One common denominator for the filter permits all norms to be compared
as integers. Rank tests stay on the original C. The unfiltered integer
adjugate computes the actual family, and T B_0=delta S T checks the
filtered identity without an unnecessary large rational inversion.

## Minimax repair and its limit

For a fixed independent selection, minimizing the largest filtered column
norm is a convex quadratic-inequality problem. Numerical optimization can
propose a filter; rounding to denominator 10^8 and checking exact integer
norms decides acceptance. Greedy reselection after an accepted filter
cannot increase that norm. Three retained rational witnesses improve
the exact mean-energy radius: the index-three case reaches a value
between 23/10 and 12/5; native J=24 lies between 7 and 15/2; ceiling
source 7 at J=24 lies between 8 and 17/2. The evidence checks the
witnesses directly and does not depend on replaying numerical discovery.
No global optimum or cofinal source-conditioned estimate is claimed.

The actual payer can increase after a selection change despite a smaller
radius. At native J=24 it changes from
12019529051592253736074869120 to13514577262073225024687886080.
The filtered radius supplies a sufficient determinant bound; it is not
the complete quotient metric. Selected square minors can discard useful
redundancy in the whole product image.

## Remaining link and controls

The native gap is still a cofinal bound on the whole integer inverse payer,
or a cheaper primitive useful member, with all terms supplied by one
ordinary positive original. The rational-filter Gram problem and exact
minimax witnesses give a concrete operation to study outside the periodic
prefix class. A source-conditioned theorem, or a way to retain whole-image
redundancy in the bound, is missing. Finite radius reductions do not supply
either. The L11242 quotient metric and full ordinary/complementary tuple
estimate remain independent open constructions; reset, re-entry, mixed
blocks, common endpoints, H1, stabilization and universal occurrence
receive no new input here.

The 3x-1 cycles through 5 and 17 have ratios 9/8 and2187/2048 and zero
reflected growing source, so fail the positive expanding native chart.
The 5x+1 cycles through 13 and 17 have ratio125/128 and fail p>q.
The fixed positive ceiling-3/2 source 7 retains its original throughout
the tests and has a different arithmetic rate. Rank, a unit filter and
nilpotent nonvanishing do not alone exclude any of these controls.
