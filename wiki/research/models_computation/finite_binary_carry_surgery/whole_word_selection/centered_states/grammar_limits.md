---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/grammar_limits
title: "Exact limits of centered grammar repairs"
desc: "Minimax, swap covariance, a terminal-only short library, and native phase-cost counterexamples delimit the coverage inference while retaining the expanding repair."
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T15:45:00Z
---

# Exact limits of centered grammar repairs

## Minimax is not source coverage

[[theory/models_computation/L9596_all_type_cycle_minimax/_index|L9596]]
proves that the lower mechanical necklace uniquely minimizes the
complete rational maximum at every fixed type, including powers.
The balanced unit-source exclusion is recorded in
[[theory/g0_cycles/L367_rc0_statement/_index|L367's balanced-necklace clause]],
using the coprimality and power reduction in
[[theory/g0_cycles/L375_c1_kernel/_index|L375]]. This is a contextual
comparison, not a premise of L9596-L9599. Even when
the minimizer is excluded arithmetically, no descent follows for an
arbitrary unbalanced integral source. For a displayed power, reduce
to its primitive word before using a primitive balanced exclusion.

## Aligned swap pullback is covariant

Suppose matching-type block pairs satisfy one affine compiler

    dS(V_i)=aS(U_i)+bD(U_i), d=2^m.

For delta(U_0,U_1)=S(U_1U_0)-S(U_0U_1), compose in both orders and
subtract. The common D terms cancel, giving

    d delta(V_0,V_1)=a delta(U_0,U_1).                  (1)

For odd complete-source D, D dividing the source defect implies D
divides the target defect. No coprimality of a and D is needed in
that direction. Thus an aligned two-block mechanical target with a
nondividing swap defect already had the corresponding obstruction
at the source. This pullback adds no new exclusion to that aligned
class. Accidental target swaps not aligned with source cuts are
outside (1).

All five block pairs of the three L9595 alphabets, over the thirty
coprime mechanical macro-types of lengths 3 through 10, verify this
scope exactly. Their defect pairs are:

| Map and source tails | Source defect | Target defect |
| --- | ---: | ---: |
| H59, 0 and 2 | 400478208 | 738381696 |
| H59, 0 and 3 | 934449152 | 1722890624 |
| H59, 2 and 3 | 533970944 | 984508928 |
| H4345, 1 and 3 | 800956416 | 1699294740 |
| H3769, 2 and 4 | 1601912832 | 2948051496 |

All 150 tested macro-words are already excluded at the source by the
stated aligned test. No finiteness theorem for exponential equations
with a fixed nonzero defect is used. Such a theorem is unproved here
and unnecessary for (1) or the conditional descent consumer.

## A complete short library has no nonterminal unit source

[[theory/models_computation/L9599_small_centered_library_terminal/_index|L9599]]
exhausts every centered partner of length at most eight for m=1,2,3.
All atomic maps contract. Their maximum source fixed points are
1,151/47,1, and their target bounds are 1,73/47,1. The source cut
congruence modulo 2^m leaves only label 1; the inverse direction
also has all positive integer cuts below 2. This excludes all
concatenation lengths, not just a finite period panel.

A complete bounded graph provides a separate diagnostic. Its vertices
are all 18,179 primitive necklaces with p<=19, D>1 and p<2k. The maps
use all those short centered pairs and the three L9595 maps, every
cyclic cut, and all parses. Integral centered inverses are added;
an L9595 inverse is added only when its odd numerator coefficient is
coprime to the full D. Imprimitive output vertices are processed too.

| Scope | Source necklaces |
| --- | ---: |
| Nonidentity forward move | 70 |
| Direct forward descent | 8 |
| Forward chain reaching a smaller maximum | 8 |
| Outgoing move with admitted inverses | 140 |
| Can reach a smaller maximum with admitted inverses | 70 |

All 62 additional descents use a single inverse move. There are 69
two-vertex and one three-vertex nontrivial weak components. Admitted
inverses do not make the graph wholly reversible. A separate test of
nonempty-common-prefix swaps with swapped suffix length at most eight
excludes 868 sources. Forward moves add no such exclusions; admitted
inverses add eight. These are exact finite observations, not density,
universal coverage, or a test of every possible swap morphism.

The structural remedy is to allow expanding atoms and select direction
by the complete phase envelope. L9597's two grammars do this. The
short-library result does not exclude longer centered compilers.

## Contracting anchors and unrestricted placements both fail

The expanding B,C words of L9597 satisfy K_s(X)=4X-3s at cuts.
At offset 6487 the native B10 source starts at 84457 and maps to
C10 starting at 318367, while complete maxima decrease
1029422 to 636734. Reversing this map contracts the anchor by
G_2 but increases the maximum from 636734 to 1029422. Thus an
anchor contraction cannot replace the every-phase cap.

For the second grammar, source A_0 H^6=UUH^6 has primitive native
offset 267443361963083 and type (54,34). It satisfies

    D=1337216809815415,
    S(source)=70882812660454930,
    S(target)=47700947376908425,
    3S(target)=2S(source)+D.

Its starts are 14176562532090986 and 9540189475381685; its maxima
are 836280317417986798 and 477561079933226206. This is a positive
native calibration of the infinite theorem, not a unit transfer.

Moving two H blocks inside that pair gives

    source = U H^2 U H^4,
    target = V1 H^2 V0 H^4.

At the same offset and type, all native parities and the same full
numerator identity hold, but

    source start = 17474094324548714,
    target start = 11738544003686837,
    source maximum = 582743917922106094,
    target maximum = 584521748470550878.

The target maximum increases. Hence the theorem's restriction to
interior gaps j=0,1 cannot be replaced by all j>=0. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/winding_search|complete 6-smooth one-period repair]]
also fails on this exact source. That failure excludes neither all
windings nor all source-dependent affine constructions.

## An all-gap rational family whose source is already too small

Let A=1011001, A'=1110100, E=10111000, E'=11001010. The map G_2
sends A H^j E to A' H^j E' for every j>=0. With t=(3/4)^j the
normalized source anchor is

    x=(23552+1863t)/(32768-6561t), 23/32<x<1.

Put y=F_A(x)=(81x+151)/128, so 1<y<2. The input to E is
z=1+t(y-1)>1, and its fifth phase is (81z+103)/32>23/4. The
target A' starts below 1; all its prefixes are below their peak
23/4 at input 1. The target E' starts below 5/4, where its full
prefix peak is below 23/4. The target H run has peak below 19/8.
Thus the complete maximum strictly decreases for every finite j.
But x<1 already forbids an ordinary unit source. This family supplies
exact rational/native-offset calibration, not unit-source coverage.

## Post-mortem and open implication

The fixed small library, aligned swap pullback, and contraction-only
direction rule each lose a necessary part of the construction. Their
repairs yield genuinely larger conditional compilers, but source
forcing is still absent. The specific open case includes a complete
unit source with no certified long block, or whose actual intervening
gaps lack a permitted pairing. No theorem forces a successful
alternative scale or a capped return. That missing input is unknown,
not refuted by a known unit example.
