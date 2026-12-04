---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/template_pivots
desc: "Integer pivots prove three-run local descent and uniform two-winding descent for arbitrary negative rational templates; source coverage remains open."
tags: []
sources: []
created: 2026-10-28T02:35:40Z
updated: 2026-10-28T04:12:46Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/template_pivots

***

Negative unit cycles can serve as integer carry references without
constructing a second positive cycle. Let a prefix P of length L and
odd count k carry a negative phase -a to -e. Its map is

    T_P(x)=-e+(3^k/2^L)(x+a).

On one actual positive integer source following P, the integer endpoint
forces 2^L dividing x+a. The pivot t=(x+a)/2^L is a positive integer.
For a cyclic word P 0^b this gives the particularly short identity

    t(2^(L+b)-3^k)=2^b a-e.

The integer lower bound t>=1 is essential. The rational cycles 19/5
and 5/7 have -1 pivots 3/5 and 3/7. Their numerator cycles use
different offsets and cannot replace the unit source.

## Complete exclusion at three runs

[[theory/models_computation/L8425_negative_template_three_run_exclusion/_index|L8425 excludes every positive nonterminal integer cycle with at most three such runs]],
separated by arbitrary zero runs, using arbitrary phases of the
negative cycles through -1, -5 and -17. There is no bound in the
statement on the individual prefix lengths or windings. A long
negative-template prefix forces an exponentially small full-period
power gap; L328's published-source-qualified logarithm estimate and
an exact remainder close the family.

This family permits arbitrarily many classical odd runs before the
exclusion is applied. For example a prefix of (110)^infinity may
wind arbitrarily often. Nevertheless it is a restricted word family.
No reduction of every ordinary cycle to three template runs is held.
No novelty comparison with every published fixed-pattern exclusion
is asserted.

## Local descent and arbitrary negative rational cores

[[theory/models_computation/L8427_negative_template_local_descent/_index|L8427 transfers the three-run bounds to finite ordinary paths]].
If a word with at most three of the original negative-template runs
first crosses below multiplier one at its final letter, its final
ordinary row is strictly below its input, unless that input is one.
Without the first-crossing condition, the only nonterminal
nondecreasing instances are 7,9,19,25 each rising by one; the next
even step falls below the input. Thus any number of such descending
blocks may be concatenated, but selecting a full decomposition
from an arbitrary cycle is still an additional obligation.

A different extension removes the bound on the core word itself.
[[theory/models_computation/L8426_negative_rational_template_descent/_index|L8426 proves descent after at least two windings of any negative rational template]],
with an optional partial winding and a contracting zero tail.
Precisely, let Q have length p and k ones with 3^k>2^p.
For r>=2, a proper prefix R of Q and b>=0, every ordinary source
following Q^r R 0^b strictly descends if its complete multiplier
is less than one. There is no period, winding, or internal-run cap.

The reference is -a/d=-c_Q/(3^k-2^p) in lowest terms. If the
matched prefix P ends at -e/d and has length L and K ones,

    t=(d*x+a)/2^L

is a positive integer on the actual ordinary source. It is an
auxiliary coordinate, not a new unit orbit. Nondecrease would imply

    (2^(L+b)-3^K)*t <=2^b*a-e,
    1-3^K/2^(L+b) <a/2^L <3^k/2^K.

For two or more windings, K>=2k. L328 and an exact power-gap
bootstrap force K<=22 and k<=11, independently of Q. The entire
remainder has 27,324 expanding cores; 222 guard tests survive the
sharp pivot bound, and none is nondecreasing. A separate whole-core
check tests 257,841 guards without that sharp pruning.

The two-winding requirement has content. At reference -29/11,
the core 1011 repeated once and followed by its first three
letters gives P=1011101. The unit source 9 follows P0 and
reaches 10 with multiplier 243/256. The endpoint-descent claim
fails at this seven-quarter winding, although a subsequent even
step reaches five.

## Ordinary sources with unbounded original run count

The rational reference -19/11 has word 1110. Put

    b_r=bit_length(27^r)-4r,
    W_r=(1110)^r 0^b_r,             r>=1.

Let x_r be the least positive ordinary residue for W_r. Every
W_r is the first multiplier crossing below one on that source.
Its literal zero tail is included. Complete comparison of the
fifteen original negative unit phases with (1110)^infinity shows
that a matched prefix covers at most six ones. Crossing into the
final zero tail cannot add ones. Since W_r has 3r ones, it needs
at least ceil(r/2) original template runs. The bound is attained:
1110111 is a prefix at -25, followed by one zero, and covers
two copies of 1110; an odd remaining copy uses 111 at -1.

Thus even genuine ordinary first-crossing prefixes have unbounded
original-template run count. For example:

| r | x_r | Final row | Minimum original runs |
| --- | --- | --- | --- |
| 1 | 23 | 20 | 1 |
| 3 | 21223 | 12749 | 2 |
| 7 | 10176144103 | 6195976258 | 4 |

L8426 handles every r>=2 as one rational-template block, and
the r=1 word is covered by the unit-template result. The
[retained evidence](../../../../theory/models_computation/L8426_negative_rational_template_descent/evidence/main.py)
checks the source residues, pivot identities, phase bound and
representative paths. This refutes a run-count bound for all ordinary
prefixes; it does not refute a bound restricted to hypothetical
nonterminal cycle minima, since these particular sources descend.

## The exact system for arbitrary connectors

Let P_i carry -a_i to -e_i, have length L_i and odd count k_i,
and be followed by a connector Q_i of length b_i, odd count h_i
and unit carry c_i. At the next matched prefix put
x_(i+1)=2^L_(i+1) t_(i+1)-a_(i+1). Direct composition gives

    2^(L_(i+1)+b_i) t_(i+1)
      =3^(k_i+h_i) t_i+2^b_i a_(i+1)-3^h_i e_i+c_i.     (1)

This is valid for every actual source segment, including every cyclic
join. It introduces no new choice of residue. Conversely, integral
positive boundary values satisfying these exact word equations give
the prescribed physical intermediate parities: the endpoint division
pays the whole word's dyadic guard. Positivity must be checked on the
reconstructed x values, not inferred merely from positive t values.

Equation (1) settles the arbitrary-connector algebra. It does not turn
the pivots into another orbit of the original unit map. On the literal
source path

    7,11,17,26,13,

the -1 prefix 111 has t=1, while the next -1 prefix 1 at 13 has
t'=7. Equation (1) reads 4t'=27t+1. No positive number of literal
Collatz steps sends one to seven, even if the output clock is changed.
Thus a recursive pivot construction needs a further operation and its
own unit-offset proof; the recurrence alone supplies none.

## Sketch and remaining link

1. Decompose the word of a hypothetical nonterminal ordinary cycle
   into negative-template prefixes and connectors on that same source.
   Such a decomposition always exists: the -1 template alone covers
   each odd run, with zero connectors.
2. Use its positive integer pivots and equation (1). This transfer is
   exact for an arbitrary number of runs and arbitrary literal connectors.
3. Exclude the resulting cyclic pivot system. L8425 handles three
   original runs. L8427 supplies a local first-crossing version, and
   L8426 handles arbitrary cores with two or more matched windings.
   **Open:** select a usable local block from every hypothetical
   cycle minimum, or control the remaining unstructured pivots.

A bound on the run count cannot follow from word combinatorics alone.
Consider the primitive positive rational words

    V_r=(11100)^r 10,             r>=3.

They have positive determinant and positive excess: their lengths and
odd counts are 5r+2 and 3r+1. The unique zero run of length one makes
the presentation primitive. Direct comparison of the fifteen negative
phases with the five phases of (11100)^infinity shows that no match
lasts more than six letters. A matched block in V_r which crosses the
distinguished 10 has length at most 6+2+6=14; every other matched block
has length at most six. Therefore a decomposition into negative-template
prefixes and zero connectors requires at least (3r+1)/14 prefixes,
since the connectors contain no ones. This is an unbounded rational
word control, not a family asserted to be integral.

The remaining issue is consequently arithmetic. The two proved
local classes do not cover all ordinary first-crossing words. The
ordinary source 27 first crosses below multiplier one after the word

    11011111010110111011110100111011011111100111100010101000100,

of length 59, reaching 23. Its minimum original-template run count
is nine, and no decomposition Q^r R 0^b with expanding Q and
r>=2 exists. Both assertions are checked exactly, including every
possible zero-tail cut. This is a counterexample to unconditional
coverage of finite ordinary prefixes, not to cycle-restricted
coverage.

The complete guard class 27 modulo 2^59 nevertheless strictly
descends along the displayed word. More generally a source-adapted
single-winding reference can always be formed from a first-crossing
word with its last zero removed. For such a word U on an odd source,
the unresolved uniform input is the comparison between its least
admissible ordinary input x_0>1 and c_U/(2^|U|-3^ones(U)). The individual 27 comparison
holds; a general proof does not follow from the two-winding bound.
This exact remainder criterion is not itself a solution or a
replacement for original-source coverage. A cycle-specific supplier
may use global cyclicity beyond these finite path tests.

The corresponding complete proposed argument is:

1. In a hypothetical nonterminal ordinary cycle, start at its own
   minimum m>1. This can be the same least-maximum cycle used by
   the chart construction; no least-minimum extremal hypothesis is
   substituted.
2. Its complete multiplier is less than one, so a first prefix
   crossing below one exists within one traversal.
3. If that prefix belongs to either proved local class, its actual
   endpoint is below m, a contradiction. This consumer is complete.
4. **Open:** prove such membership on a cycle minimum, or prove the
   remaining source-specific residue comparison. The ordinary 27
   prefix shows why finite-path membership alone is insufficient.

The first-crossing-restricted single-winding comparison was tested
on all 49,999 odd inputs from three through 100,000. Every input
reached its first crossing within 135 steps and strictly descended.
The retained evidence reruns exactly this finite observation with a
2,000-step cap. It is not a universal theorem or a weaker-keystone
claim. For one winding, K>=2k is lost, so the established exponential
estimate does not resolve the new input.

There is a pattern-free size constraint on the remaining input.
[[theory/models_computation/L8428_first_crossing_size_bound/_index|L8428 bounds a nondecreasing first-crossing source]]
by

    x <= floor(K*3^K/(3*(2^N-3^K))),
    N=bit_length(3^K),

where K is the crossing's odd count. Each odd position contributes
at most 1/3 to C/3^K because its preceding multiplier has not yet
fallen below one. Exact power gaps give a maximum input bound of
99,729 for every K<=970. The complete ordinary-input check above
therefore proves descent throughout that odd-count range, without
any template restriction. At K=971 the bound is 330,587, so the
same input check does not cover the remainder.

This finite consequence does not bound K universally. The next
input would be control of the first-crossing time for an ordinary
source satisfying this size constraint, or additional constraints
from the source being a cycle minimum. The source-adapted
single-winding comparison remains open beyond the proved range.

## What cyclic charts do and do not prove

For comparison, a guarded chain of affine chart identities

    T_(u_i) F_i=F_(i+1) T_(w_i)

that returns to its starting chart and source phase emits a genuine
integer cycle. With nonzero chart slopes, multiplying the derivatives
shows that its complete output length and odd count equal those of
the consumed source traversals. Conversely, if F(x)=y are periodic
points with proportional types, common repetitions of their words
give the one-block affine identity: both sides have the same slope
and agree at x.

This converse concerns the unconstrained one-block identity. It
does not imply membership in any chosen return alphabet, or any
intermediate height bound. The necessity of constructing a smaller
cycle is the minimality argument's requirement, not a theorem that
source-dependent descent is impossible.

There is also a conditional local-continuation version. Suppose an
infinite guarded execution advances the cyclic source indefinitely,
keeps every output row in {1,...,M-1}, where M is the source maximum,
and uses centers in a fixed
finite set of negative numbers. At a synchronization state, the source
phase, output integer y and center v determine the slope uniquely by
s=(y-v)/(x-v). There are finitely many such states. A repeated state
therefore gives a closed chart identity with positive source winding.
Its output has the source's positive excess and is nonterminal.
This would contradict least-maximum minimality. The unsupplied input
is indefinitely continuing the exact guards and height bounds; this
lemma neither supplies that continuation nor requires a fixed lower
bound on chart slopes.

All arguments here are author-recorded. The complete numerical
remainders are retained with L8425-L8428. Original-source selection,
general cyclic assembly and indefinite bounded continuation remain open.
