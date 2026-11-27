---
name: research/models_computation/relational_induction/top_bit_trace/failures
desc: "Exact counterexamples to fixed catalogues, rescheduled head clocks, reset prices, fixed-center ranks and remaining-head scalar ranks."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/models_computation/relational_induction/top_bit_trace/failures

***

These failures delimit steps of the
[[research/models_computation/relational_induction/top_bit_trace/_index|original top-bit proof sketch]].
None refutes convergence or the original B2 bound. Each repair must
retain one positive integer n, its genuine head h, all native guards
and the unchanged original price.

## Fixed mixed catalogues and the wrong hard calibration

**Missing input:** a finite collection of literal incoming and outgoing
words covering every hard original. This is false in the bounded-word
class by
[[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_index|the bounded-word obstruction]].
At n=-1 modulo 2^j with 3^e dividing n, no smaller ancestor of
T^j(n) uses at most j+e odd letters, however many even letters it has.
This does not constrain every later endpoint or every unbounded macro.

The least positive CRT representative is not always in H. At j=3,
n=135 has b=7 and the actual prefix

    135,203,305,458,229,344,172,86.

Its first descent is clock seven, so it lies outside H. Also the j=8
representative n=1043199 has
T^19(n)=1057433=T(704955), with 704955<n. The initial all-O run
has length only eight. Applying its obstruction at clock nineteen would
drop the hypothesis. The proof of
[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_index|the top-bit reduction gives a genuine hard Mersenne family and an unbounded original-head merger]]
instead. This repair closes that calibration, without a universal
coverage result.

## Clock schedules and price resets

**Missing input:** the source must pay by the time a simple schedule
exhausts the head. The following rules are false.

| Proposed rule | Exact unpaid witness |
| --- | --- |
| Match source parity to the current head by a complete same-parity run, then step both once | At n=7,h=3 the four source endpoints are 11,17,13,10 at source clocks 1,2,4,6; the head is already 2. No source point has entered S_7. |
| One complete source O/E run per head letter | At n=27,h=11, nine runs end at 319 at clock 33, outside S_27. |
| Two runs for an arbitrary smaller convergent head | At n=27,h=5, tau(h)=3 and six runs end at 445 at clock 23, outside S_27 for this head. |
| Re-take the source's top-bit head after each scheduled transition | After two runs from 27 the source is 121 and the original head is 17; the new head 57 exceeds the original price 27 and has clock 21 rather than nine. |

For the genuine pair (27,11), first descent is at clock 59, value 23,
in source run 15. The head's full first-arrival clock is nine, its
first-descent clock five, and its run count three. Consequently these
compressed replacements for B2 also fail:

| Proposed budget | Runs | Unpaid endpoint |
| --- | ---: | ---: |
| 2*(tau(h)-b) | 10 | 911 at clock 41 |
| 2*sigma(h) | 10 | 911 at clock 41 |
| Twice the number of head runs | 6 | 445 at clock 23 |

Every intermediate point is checked against [1,27) and the whole
original head orbit. The full B2 allowance of eighteen runs passes this
input. Its top-bit provenance and its entire original clock are essential
to avoid these counterexamples; their sufficiency is unknown.

Re-pairing by the largest dyadic remainder below the original price
also does not give a rank. At n=27 its first hard blocks change
(source,head,shared length)=(27,11,4) to (47,15,5). Source, head,
head popcount, shared length and sigma(head) minus shared length all
increase. This failure permits a history-dependent invariant; it does
not forbid every re-pairing construction.

## Fixed and moving center ranks

**Missing input:** a centered valuation must decrease across a change
of expanding word. For W0=OOE and W1=OEO, the
[[theory/models_computation/relational_induction/L8265_postprefix_center_recharge/_index|exact post-prefix family]]
has valuations (1,4) before one W1 and (3r,1) after it. At r=2,q=385
there is a complete original-head certificate and no merger anywhere in
the displayed source prefix. Both the sum and the maximum increase on
unpaid states. This disproves those two scalar repairs, including one
that stores both centers instead of only the active center.

**Missing input:** a finite fixed root set containing -5 closes under
all inverse W1 transports. This is false: repeated pullbacks require

    c_j=-7+2*(8/9)^j,  j>=0,

which are distinct. Their first values are -5,-47/9,-439/81. This
obstructs only that particular finite-root closure requirement. It is
not an impossibility theorem for finite grammars or original-head ranks.

**Missing input:** closeness to the actual remaining head orbit gives
a decreasing scalar. At n=27,h=11, allow two source runs per head
letter and let S_j be the suffix of the head certificate through 2.

| Head clock | Source | Current head | Maximum v2(abs(source-y)), y in S_j | Sum of those valuations |
| --- | ---: | ---: | ---: | ---: |
| 0 | 27 | 11 | 4 | 7 |
| 1 | 121 | 17 | 3 | 7 |
| 2 | 103 | 26 | 1 | 2 |
| 3 | 445 | 13 | 4 | 7 |

The full source prefix is unpaid. Both scalar candidates increase from
clock two to three despite the shrinking target suffix. Putting the head
clock first in a lexicographic order proves finite checker termination,
but does not prove a paid terminal boundary.

## Remaining gap and next mathematical test

The exact original-conditioned numerator N_W retains the consumed
head prefix, the full source carry and the original n,h; see the
[[research/models_computation/relational_induction/top_bit_trace/word_carries|word-carry identity]].
It has been tested across the genuine post-prefix recharge. The missing
input is a bound on successive changes of these word displacements from
one fixed head certificate, or another paid relational composition.
Its standing is unknown. A further finite census alone would not supply
the bound. None of the scalar counterexamples excludes a relation using
both complete affine carries and the original certificate equation.

The local backward terminal logarithm expression in the general
head-certificate construction gives no such bound. Failure of an
elementary valuation simplification does not prove that no closed
identity exists. No unrederived logarithm estimate is a premise, and a
bound for one fixed local terminal parameter would not automatically
price arbitrary earlier histories.
