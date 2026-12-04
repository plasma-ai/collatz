---
name: theory/models_computation/L8428_first_crossing_size_bound/_proof
desc: "The first-crossing prefix inequalities bound the carry, reducing the range through 970 odd steps to a complete ordinary-input check."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/L8428_first_crossing_size_bound/_proof

***

Use the shortcut map T(x)=x/2 at even integers and (3x+1)/2 at
odd integers. A word W of length N, with K ones, has affine map

    T_W(x)=(3^K*x+C)/2^N.

Number the ones by j=0,...,K-1, and let a_j be their positions
starting at zero. Direct composition gives

    C/3^K = sum_j 2^a_j/3^(j+1).                    (1)

Assume W first crosses below multiplier one at its final letter:
its full multiplier is less than one, and that of every proper
prefix is at least one. The prefix before the jth one has multiplier
3^j/2^a_j>=1. Each term in (1) is consequently at most 1/3, so

    C <= K*3^K/3.                                  (2)

If the input is even, the first crossing is its immediate halving,
which strictly descends. Otherwise K>=1. The last letter must be
zero, because an odd step multiplies the coefficient by 3/2.
Immediately before that zero the coefficient is at least one.
Therefore

    2^(N-1) <= 3^K < 2^N,
    N=bit_length(3^K).                             (3)

Writing D=2^N-3^K>0, a nondecreasing endpoint y>=x would imply
D*x<=C. For ordinary integer x, (2) gives the exact bound

    x <= H_K := floor(K*3^K/(3*(2^N-3^K))).         (4)

The integrality of x is used both in taking this floor and in the
following complete remainder. The carry inequality itself also
holds on compatible positive rational paths; it does not exclude
their cycles.

## Complete finite remainder

The [retained program](evidence/main.py) evaluates (4) in exact
integer arithmetic for every K=1,...,970. It checks

    max H_K = 99729,
    argmax H_K = {306}.

It follows that any nondecreasing instance with K in this range
is an odd integer in [3,99729]. The program follows every odd
integer from three through 100,000, updating the literal integer
row and the exact multiplier until its first crossing. All 49,999
inputs cross within 135 steps and every endpoint is strictly
below its input. A 2,000-step cap is an enforced failure condition,
not an assumption that uncomputed paths terminate. The check also
verifies the affine endpoint identity and (2)-(3) on every input.
This excludes every remaining case allowed by (4).

For scope, the program also evaluates K=971. Its N is 1539 and
H_K is 330587, so the same finite input check does not cover it.
Increasing a finite cutoff is not a proof of the unbounded case.

At a nonterminal ordinary cycle's own minimum m>1, the complete
period multiplier is below one: its positive carry C and positive
fixed point require 2^N-3^K=C/m>0. Hence a first crossing exists
within that period. Its endpoint cannot be below m. The proved
finite statement therefore forces its odd count to be at least 971.
No different extremal cycle is chosen in this deduction.

## Controls and standing

The terminal input one returns to one at its first crossing 10,
and is explicitly excluded from strict descent. The rational unit
cycles through 5/7 and 19/5 survive because they are absent from
the ordinary integer remainder. Clearing their denominators gives
offset-seven and offset-five cycles, not new unit sources. With
odd offset c instead of one, the carry in (1) is multiplied by c;
(4) is not the asserted unit bound. With multiplier five the power
gap and carry bound change; for example the cycle through 13
has a contracting first-crossing word 1110000. For 3x-1 the
positive-carry argument does not apply to its cycles. The program
checks these native cycles, including those through 17 for both
control maps.

This is a complete author argument with a finite computational
remainder, tier 0. No external theorem or claim about the unknown
single-winding extension is used as a premise.
