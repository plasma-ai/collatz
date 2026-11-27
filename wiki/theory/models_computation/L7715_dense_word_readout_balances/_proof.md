---
name: theory/models_computation/L7715_dense_word_readout_balances/_proof
title: "Proof of exact balances against dense word readouts"
desc: "Exact arguments and the scope of the finite certificates."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# Proof of exact balances against dense word readouts

***

Let Q be the 20916-state reachable product of the two dense weighted
quotient transition tables in L7710. This section discards their original
weights and permits arbitrary new weights on every transition and end
state. For n>1, let Phi(n) record each transition's multiplicity along the
canonical most-significant-first ternary word, followed by its final-state
indicator. Its dimension is 4*20916=83664. Set Phi(1)=0 so that the halted
value at 1 is zero. Scalar readouts have form theta dot Phi(n).

The retained 85-edge certificate gives 85 positive rational weights z_n on
literal unit sources 7<=n<=512. Independently rebuilding the product and
multiplying the weights by 2821 gives positive integer coefficients with

    sum_n z_n [Phi(n)-Phi(T(n))] = 0

in every one of the 83664 coordinates. Here and below a displayed sum
uses the stored rational weights or their common integer scaling as
specified. All sources and targets are actual positive ordinary integers;
no formal block path or changing CRT realization is used.

**Consequence, proved by the retained finite integer identity:** no
finite lexicographic tuple of additive readouts on this fixed dense word
machine pays every literal unit edge. This includes arbitrary signed
transition and final weights. If each edge difference were strictly
lexicographically positive, their positive weighted sum would be strictly
lexicographically positive: take the earliest nonzero coordinate among
these finitely many vectors. Yet the identity makes the sum zero at
every coordinate of every possible readout. This contradiction does not
need nonnegative costs, graph potentials, a bound on tuple dimension, or
conservation on individual internal loops.

Thus the fixed-machine readout problem from this fixed structure is settled
negatively, more strongly than its nonnegative cone formulation. It does
not exclude a changed transition table, a nonlinear state readout, a
matrix cone, or a general synchronous order. It also does not say that
no rank exists on the finite set of integers involved: only this feature
map has the displayed collision of weighted edge differences.

## Separable budget repair: carry exact unbounded binary budgets

Adjoin to Phi the four natural features

    B(n) = (v2(n), v2(n+1), v2(n+10), bit_length(n)),  n>1,
    B(1) = 0.

These are exact functions of the same ordinary integer. In particular,
Q=EOO has 8y=9x+10 and y+10=9(x+10)/8, so v2(n+10) spends exactly three
on each compatible Q transition. It retains the unbounded divisibility
budget that a bounded residue window loses. The original 85-edge identity
no longer supplies a certificate for this enlarged feature map: under
its integer scaling 2821, these four new differences sum respectively
to (-1008,901,-612,5), with positive as well as negative coordinates.

The retained 115-edge certificate has a 115-edge exact certificate.
Its maximum source is 6743986289, from the held literal packet. With
integer scaling 2781766, the sum of augmented feature differences is zero
in every coordinate except the v2(n) coordinate, where it is -185502.
Every certificate coefficient is strictly positive. Therefore no finite
lexicographic tuple with nonnegative coefficients on these features pays
all unit edges. More precisely, the old transition weights, final
weights and the other three budget weights may have arbitrary signs;
it suffices that each coordinate's coefficient on v2(n) is nonnegative.
The weighted sum is then componentwise nonpositive, contradicting strict
lexicographic positivity as above.

This is a precise fixed-feature failure. It does not forbid negative
v2(n) coefficients compensated by other growth terms to keep a rank
natural, nor does it forbid state-dependent valuation coefficients.


## Scope and controls

The exact balances concern the fixed feature map. A finite positive
weighted sum of strictly lexicographically positive vectors is positive,
whereas the checked sums vanish or are componentwise nonpositive.
No assumption about conservation on individual loops is used. Every
summand is an actual positive-integer edge; their balance is not a cycle
of the map. State-dependent budgets and other transition structures
are outside this theorem. Literal signed and quinary control cycles
have zero total feature difference for every function, and are replayed
in the evidence. No all-edge rank or conjecture proof follows.
