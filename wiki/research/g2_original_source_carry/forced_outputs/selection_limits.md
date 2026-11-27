---
name: research/g2_original_source_carry/forced_outputs/selection_limits
title: "Minimum, finite banks and the limits of heuristic barriers"
desc: "Exact scope corrections for component minima, finite-bank selection, late payment and a proposed persistence rate."
tags: []
sources: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:00:00Z
---

# Minimum, finite banks and the limits of heuristic barriers

***

## Complete minima and components

For n in S, minimality is exactly B(n) intersect S empty. S is a union of
literal components. Thus the partition into cheaper joining sources, bounded
outside sources and divergent outside sources is valid. A divergent outside
source is excluded precisely by failure of H2. Another valid conditional statement is: a whole
consumer putting H(n) in S forbids cheaper members of Comp(H(n)).

The assertion that this supplies no correlation or further information is
UNPROVED. A restatement of a premise does not classify its arithmetic
consequences or prohibit a contradiction proof using them. Saying that a
successful source theorem eventually derives a cheaper member of S is its
intended conclusion, not a circularity objection to deriving it.

The reduction of the component floor to a finite-window condition is likewise
UNPROVED. Its proof bounds the values of B_b, whose members are OUTSIDE the
component. It gives no bound on the first join times of potential cheaper
component members, and no terminating certificate that a fixed cheap orbit
never joins. The finite bank gives finitely many clocks IF those joins are
already known to occur; it supplies neither a uniform nor an acquired horizon.
The finite-floor counterexamples do not satisfy the complete-minimum premise.
No counterexample to a Collatz S-minimum is claimed. Neither statement is an established corollary or a method-exhaustion theorem.

## Finite selection and its scope

For one fixed finite bank and prefix-closed Pi_m(t),

    (for every t some m has Pi_m(t)) iff (some m has Pi_m(t) for all t).

Proof: otherwise take the maximum of the finitely many failure clocks. This
is PROVED. Constants and majorants must be fixed: merely requiring each finite
partial deposit sum to be finite says nothing about its infinite sum.

The inference "a joint inequality is therefore no credible repair" is
UNPROVED. An existential equivalence does not say that the joint form is as
hard to establish by a particular arithmetic argument. Even non-prefix-closed
cofinal events select one member on an infinite subsequence by finite
pigeonhole; the consumer in L4523 already uses this. There is no general
method-exhaustion theorem here. Uniform finite sum bounds and same-source
full D remain the actual missing inputs.

## Properness and late source payment

A divergent ordinary orbit eventually leaves every finite sublevel of J9.
This is PROVED, because any repeated integer makes an ordinary orbit bounded.
It does not imply that every source paid at a later input grows.

Exact counterfamily to that inference: x=4u-1, u>1 odd, q=u, k=1 gives

    m=2^k(x+1)/q-1=7,
    J9(m)=8 < 4u^9=J9(x),
    T(m)=11,    T(m)+1=(3/u)(x+1).

The same source is even cheaper than the fixed original 15 (J9=16), for every
u. This is a family counterexample to the asserted implication from properness,
not a hypothetical divergent-orbit counterexample. More generally, bounded-depth
late inputs offer Mersenne members of a finite set, rather than forcing every
late source to infinity.

Strongest direct repair, PROVED: if such a cofactor source m=2^k h-1 is
originally paid against fixed n, then

    k <= v2(m+1) <= log2 J9(m) < log2 J9(n).

So its INITIAL k-odd head has a uniformly bounded clock. The finite original
bank and these bounded head clocks give only finitely many endpoint values.
Late payment alone cannot supply growing outputs. Following the same source
beyond that head is the still-open continuation problem. In the displayed
counterfamily the slope 3/u tends to zero and the output remains 11.

## Literal joins and the persistence heuristic

The half-source law for n>1 with word 1^d00 is correct and already held:
T^(d+1)((n-1)/2)=T^(d+2)(n), at half the original J9 price. This gives a
literal minimum exclusion on that cylinder, not an obstruction to proving
other literal joins. The identity is used only at its existing scope.

The proposed exact bounded-span persistence exponent is FALSE even in its
fair-coin model. With E=0 and prescribed input (110)^k, persistence at every
clock requires the source to copy every bit, with probability 2^(-3k).
Its rate per step is ln2, whereas ln2-H(2/3)=0.056633... . The latter is a
terminal binomial large-deviation rate, not the stated path-survival rate.
For fixed positive E, path survival also needs its own killed-walk analysis.
The terminal estimate may be an upper bound; the displayed equality is invalid.

No independence theorem for these arithmetic pairs has been supplied. Nor
would a density or Hausdorff-dimension exceptional-set statement exclude one
fixed positive integer. The dimensional subtraction in the proposed heuristic is heuristic,
and the rate for a bounded-count certificate cannot be assigned unchanged to
all relative-cost envelopes with unbounded counts. The exact count of B(n)
also has leading asymptotic

    |{m:J9(m)<J}| = J^(1/9)/(2(1-2^(-1/9))) + O(log J),

with constant 6.745336..., not 13.5 (the cofactors are odd). Finite random samples are diagnostics only. L4936 supplies a paid joining source p for delays k<=17 that a stripped-source bank omits; the evidence replays k=1 through18 and that exact price wall. Thus they cannot support "no credible repair".

First scope test of the suggested L302 shortcut: its held M4 is explicitly a
black-box interface, and its reconstruction leaves a joint-invariance bridge
open. It supplies no joint parity independence theorem for these fixed paid
pairs, still less a pointwise method-exhaustion theorem. No new Tao theorem is
assumed or imported. These observations supply no universal method-exhaustion theorem.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.
