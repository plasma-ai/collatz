---
name: theory/models_computation/L9486_no_automatic_strict_extension/_proof
title: "Proof by finite dyadic-ray cuts"
desc: "Synchronous padding makes ray-cut rows finite, whereas exact Collatz blocks force an arbitrarily long strict chain of these rows."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof by finite dyadic-ray cuts

***

Write R(x,y) in the direction from a larger element to a smaller one.
All numerals in the proof encode positive ordinary integers. A canonical
binary word is read least significant digit first and ends in 1. Write
w(x) for this word and |x| for its length. Reverse a most-significant-first
numeric-aligned automaton first if necessary. Determinize and complete
the automaton, and let Q be its number of states.

## The finite-row lemma

Let D be any subset of the positive integers closed under doubling. Suppose
R is transitive on D, is synchronous regular on D x D, and contains
R(2y,y) for every y in D. Define, for x,y in D,

    E(x,y) iff there is a k>=0 with R(2^k y,x).

For fixed x,y, once R(2^k y,x) holds it holds for every larger k:
use the literal halving edges from the larger power to that power and
transitivity. Consequently

    E(x,y) iff there is a k>=|x| with R(2^k y,x).                 (1)

Let p be the padding symbol: a fresh end marker or zero, according to the
chosen encoding. For k>=|x| the complete minimal convolution on the right
of (1) is exactly

    (0^|x|, w(x)) (0,p)^(k-|x|) (w(y), p^|y|).                 (2)

Here zero on the first track is a genuine low-order digit, even when
p is a fresh symbol. The first track has not ended. Its final word w(y)
ends in 1, so (2) is canonical and has no redundant terminal column.

Let q_x be the automaton state after the first block (0^|x|,w(x)).
The truth of (1) is now determined by q_x and w(y): from q_x, read an
arbitrary number of (0,p) columns and then the fixed final block in (2).
Thus there are at most Q different rows

    {y in D : E(x,y)},       x in D.                            (3)

No regularity of D, well-foundedness, totality, or rank representation is
used in this lemma. If R is presented on a larger domain, its acceptance
on D x D is all that is used. Transitivity is essential to (1); mere
inclusion of halving edges does not give that equivalence.

## One source above an entire ray

Suppose R is irreflexive and transitive and contains every nonterminal
shortcut edge on positive integers not divisible by 3. Fix such a y.
The integral block construction in the sections "A positive integer block
with a long zero interval" and "Pumping keeps the source fixed" of
the [proof of L9483](../L9483_padding_rank_increments/_proof.md) applies
before any use of well-foundedness there. Its data are

    3^k > 2^(k+Q+1) y,
    2^j y = -1 modulo 3^(k+1),       j>=1,
    H=(2^j y+1)/3^k,
    x=2^k H-1.

The congruence has arbitrarily large solutions j because 2 generates the
units modulo 3^(k+1). The cited proof includes the elementary order
calculation. Here H is an odd positive multiple of 3. In particular x
is a positive integer not divisible by 3, and the literal k-step path is

    T^i(x)=3^i 2^(k-i) H-1,       0<=i<=k,
    T^k(x)=2^j y.

Every source before the endpoint is odd and greater than one. Every
intermediate integer is not divisible by 3: x is -1 modulo 3 by the
condition on H, and the displayed values with i>=1 are also -1 modulo 3.
The genuine halving path from 2^j y to y stays in the same domain.

Transitivity puts R(x,2^j y) in the relation. The estimate

    |x| <= j-Q

gives at least Q consecutive columns consisting of source padding and
target zero before the target's top word w(y). A repeated automaton
state in this interval yields a positive loop length p_0 and forces

    R(x,2^(j+p_0*t)y)       for every t>=0.

These pumped targets are forced comparison pairs; they are not asserted
to occur on the actual orbit of x. For any fixed r>=0 choose t with
j+p_0*t>r. The actual halving path from that pumped target to 2^r y,
followed through transitivity, gives

    R(x,2^r y)       for every r>=0.                            (4)

This use of transitivity turns the unbounded arithmetic progression of
exponents into domination of the whole ray. No reversal of a Collatz
trajectory or uncorrelated suffix lift is used.

## Contradiction with the finite rows

Start with y_0=1. Apply the preceding construction repeatedly, choosing
y_(i+1) to be the resulting x for y_i, for 0<=i<Q. All y_i are positive
and not divisible by 3. They satisfy

    R(y_(i+1),2^r y_i)       for every r>=0.                    (5)

Irreflexivity ensures that these y_i are distinct. If i<j, transitivity
of (5) gives R(y_j,2^r y_i) for every r>=0. It follows that

    E(y_i,y_i) is true,       E(y_j,y_i) is false.

The first assertion uses R(2y_i,y_i). If the second were true, some
R(2^r y_i,y_j), together with R(y_j,2^r y_i), would force a reflexive
pair by transitivity. Therefore the Q+1 rows of E indexed by y_0,...,y_Q
are pairwise distinct, contradicting (3).

This proves the impossibility already on the unit domain. A relation on
all positive integers would restrict to that domain and satisfy exactly
the same argument. It need not be well founded for the contradiction.

## Saturated forward-invariant complements

Let V satisfy the assumptions in the claim, and put

    D={n>=1 : n not in V and 3 does not divide n}.

D is nonempty and closed under multiplication and division by 2 wherever
the latter is integral. Suppose R is a synchronous regular, irreflexive,
transitive comparison on the complement that includes every internal
shortcut edge. Restrict attention to D.

Choose y_0 in D. For y in D, all 2^r y are outside V. In the integral
odd block above, the endpoint 2^j y is outside V. Forward invariance of
V implies that every earlier source on this same literal finite path is
outside V as well. The unit check above puts all of them in D. Hence
the path, pumping and halving argument still proves (4), with x in D.

The finite-row lemma and the construction of Q+1 different rows now apply
unchanged. Regularity of V and any bound on its orbit heights are
unnecessary. The halt at one causes no exception: every odd-block source
exceeds one, and each halving edge used has source greater than one.

## Controls and scope

The signed shortcut map has the literal cycles through 5 and 17, and the
quinary map has the literal cycles through 13 and 17. A transitive relation
containing the edges of any such cycle is already reflexive there, so
these controls cannot admit the prohibited strict all-edge comparison.
The argument supplies no termination assertion for either map.

For pure halving, numerical greater-than is a synchronous automatic
strict order. Its dyadic-ray cut has just one row: any y has a large
enough doubling above any fixed x. It has no source above an entire
dyadic ray, so the odd-block step is absent. Likewise higher-ordinal
automatic orders may contain all halving edges without satisfying (4).

The finite-row lemma relies on numeric alignment and synchronous reading.
It does not apply to independent variable delays of the tracks, to a
nonregular transitive closure of a regular relation, or to arbitrary
computable rankings. No conclusion about the truth of the Collatz
conjecture follows from excluding this certificate class.
