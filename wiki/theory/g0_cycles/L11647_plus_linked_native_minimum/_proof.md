---
name: theory/g0_cycles/L11647_plus_linked_native_minimum/_proof
desc: "Exact minimum bound, complete native enumeration and half-linkage witness."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11647_plus_linked_native_minimum/_proof

***

## Statement and fixed-point witness

This proves the classification on the [claim card](_index.md), at author
standing. Put T_d(x)=(3x+d)/2^v2(3x+d). At d=191 the displayed word has
phases

    (47,83,55,89,229,439,377,661,1087,863,695,569,
     949,1519,1187,469,799,647,533,895,719,587,61,187).

Every edge, including the last, is literal and has the specified exact
valuation. All 24 phases are distinct. Thus its primitive period is 24,
its total clock is 46, and its maximum is 1519. For a word w define
C(w)=sum_i 3^(K-1-i)2^(sum_(j<i)e_j), D(w)=2^A-3^K.
The fixed-point identity is D(w)x_0=d C(w), so the unit conductor is
D(w)/gcd(D(w),C(w)). Exact substitution gives conductor 191.

At zero-based cut 11 the two twelve-letter halves each have clock 23.
Their carries are 6629737 and 24469835. Therefore

    D_h=2^23-3^12=7857167=191*41137,
    E=2^23+3^12=8920049,
    Delta=-17840098=-2E,   Sigma=31099572.

The full plus factor cancels. The half determinant does not cancel
against Sigma, consistently with the nonunit conductor.

## Complete finite reduction

For k>=1 let a_k be the bit length of 3^k, and let beta_k be the least
positive integer B such that (3B+1)^k<2^a_k B^k. This integer exists and
is found by exact doubling and bisection. Suppose a positive period-k
cycle at positive forcing d has minimum n>=d beta_k. Multiplying its
literal rows gives

    2^A=product_i(3+d/x_i) <= (3+1/beta_k)^k < 2^a_k.

But 2^A>3^k forces A>=a_k, a contradiction. Thus every such cycle has
an odd minimum n<d beta_k. The largest beta_k for k<=24 is 147, so
all required minima are odd integers below 28077.

Enumerate every such n. A periodic phase cannot be divisible by 3 when
3 does not divide d, since the preceding row has nonzero residue modulo
3 after division by its power of two. Such n can be skipped. For each
remaining n follow at most 24 literal steps. A drop below n rules out n
as a cycle minimum; a first return gives its actual primitive period.
There is no orbit-height truncation. The enumeration finds only the
fixed point 191, with exponent 2, and the displayed 24-cycle. The
shared helper omits the distinguished fixed point from its returned
nontrivial list; the driver checks that this list is exactly
[(47,24,46)]. No other period-24 maximum is available.

The implementation `source_admission/evidence/util/first_tests.py`,
relative to the nonaffine_words research directory, reconstructs the word
and calls `native_traces/evidence/util/arithmetic.py` for this exact scan.
All arithmetic is unbounded Python integer arithmetic. The complete
entry point and its dependency paths are on the claim card.

## Consequence and controls

A non-distinguished target of smaller original rank cannot exist at this
forcing. Arbitrary transients, changed counts or a different transformation
cannot evade that classification. Hence plus linkage by itself cannot
supply such a target. The clock ratio is below two, but the minimum is
47<573, so the stronger minimum guard excludes this example.

The argument is a classification at forcing 191. It claims no exclusion
at unit forcing, for the 3x-1 cycles through 5 or 17, the 5x+1 cycles
through 13 or 17, or the negative unit cycles. Those are separately
retained controls in the linked research. Every stated native phase is
one positive integer in the same entire orbit, not merely an admitted
rational anchor.

## Verification

The proof reduction and finite replay are author-recorded. The replay
uses no cached classification and confers no independent tier. Ordinary
source coverage remains open.
