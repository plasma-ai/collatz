---
name: theory/models_computation/L13430_orbit_pair_relation_cycles/_proof
title: "Proof by a repeated low-order state"
desc: "Pumped odd blocks put each constructed unit above a whole dyadic ray of the previous one, and a repeated automaton state closes the cycle."
tags: []
sources: []
created: 2026-10-31T00:00:00Z
updated: 2026-10-31T00:00:00Z
---

# Proof by a repeated low-order state

***

Write S(x,y) in the direction from source to target. All numerals in the
proof encode positive ordinary integers. A canonical binary word is read least
significant digit first and ends in 1. Write w(x) for this word and |x| for
its length. Reverse a most-significant-first numeric-aligned automaton first
if necessary. Determinize and complete the automaton, and let Q be its number
of states. Let p be the padding symbol: zero or a fresh end marker, according
to the chosen encoding.

## A unit above a whole dyadic ray

Fix a positive y not divisible by 3. The integral block construction in the
sections "A positive integer block with a long zero interval" and "Pumping
keeps the source fixed" of the
[proof of L9483](../L9483_padding_rank_increments/_proof.md) applies before
any use of well-foundedness there. Its data are

    3^k > 2^(k+Q+1) y,
    2^j y = -1 modulo 3^(k+1),       j>=1,
    H=(2^j y+1)/3^k,
    x=2^k H-1,

and the literal k-step path is

    T^i(x)=3^i 2^(k-i) H-1,       0<=i<=k,
    T^k(x)=2^j y.

Here H is an odd positive multiple of 3, so x>1 and x is -1 modulo 3. Every
source before the endpoint 2^j y is odd and greater than one, so (x,2^j y) is
a halted orbit pair and belongs to S. The estimate

    |x| <= j-Q

gives at least Q consecutive columns (p,0) in its convolution before the
target's top word w(y). A repeated automaton state in this interval yields a
loop length p_0 with 1<=p_0<=Q and forces

    S(x,2^(j+p_0*t)y)       for every t>=0.                      (1)

These pumped targets are forced pairs of S; they are not asserted to occur on
the actual orbit of x. For any r>=0 choose t with j+p_0*t>r. The genuine
halving pair (2^(j+p_0*t)y,2^r y) has every source at least 2, so it belongs
to S, and

    x -> 2^(j+p_0*t)y -> 2^r y                                    (2)

is a path of two S pairs. No transitivity merges them into one pair.

## A chain of units

Start with y_0=1. For 0<=i<Q, let y_(i+1) be the x constructed above for
y=y_i, with j_i and p_i in place of j and p_0. Each y_i with i>=1 exceeds
one and is -1 modulo 3. The orbit of y_(m+1) reaches 2^(j_m)y_m through odd
sources greater than one, and then reaches y_m through even sources at
least 2. Composing these orbit segments, (y_l,y_(i+1)) is a halted orbit pair
whenever i+1<l. With (1) and (2), for every i<l and every r>=0 there is the
path

    y_l -> y_(i+1) -> 2^(j_i+p_i*t)y_i -> 2^r y_i,                (3)

with t chosen as above and the first step omitted when l=i+1.

## The closing pair

For a positive z let q_z be the automaton state reached from the initial
state after the block (0^|z|,w(z)). For positive z and z', the complete
minimal convolution of the pair (2^|z| z',z) is exactly

    (0^|z|, w(z)) (w(z'), p^|z'|).                                (4)

Here zero on the first track is a genuine low-order digit, even when p is a
fresh symbol. The word ends in the final 1 of w(z'), so (4) is canonical.

The Q+1 states q_(y_0),...,q_(y_Q) lie among Q states, so there are i<l
with q_(y_i)=q_(y_l). The halving pair (2^|y_i| y_i,y_i) is a halted orbit
pair, so by (4) the block (w(y_i),p^|y_i|) leads from q_(y_i) to acceptance.
The same block read from q_(y_l) is therefore accepted. By (4) the accepted
word is the convolution of (2^|y_l| y_i,y_l), so

    S(2^|y_l| y_i, y_l).                                          (5)

## The cycle

Take r=|y_l| in (3) and close the path with (5):

    y_l -> ... -> 2^|y_l| y_i -> y_l.

This is a cycle of S through y_l, which is -1 modulo 3 and so not divisible
by 3. Repeating the cycle gives an infinite sequence of successive S pairs, so
S is not well founded. If S is transitive, the cycle gives S(y_l,y_l). Every
orbit pair used above lies on an orbit that reaches y_0=1. No transitivity,
irreflexivity, totality or well-foundedness of S is assumed.

## Consequences and scope

The hypotheses of L9483 include well-foundedness, so no relation meets them,
and its rank bounds hold only vacuously. A transitive relation R containing
every nonterminal shortcut edge contains every halted orbit pair, by induction
on the number of steps. The cycle then gives R(y_l,y_l), so R is not
irreflexive. This recovers the impossibility of
[[theory/models_computation/L9486_no_automatic_strict_extension/_index|L9486]]
on all positive integers without its finite-row lemma. Its unit-domain and
complement assertions are not covered here.

For pure halving, numerical greater-than is a synchronous well-founded
relation containing every halving orbit pair. It has no odd block, so (1) has
no counterpart: no element lies above every 2^r y for a fixed y. The closing
pair (5) relies on numeric alignment and synchronous reading. The argument
does not apply to independent variable delays of the tracks or to top
alignment. No conclusion about the truth of the Collatz conjecture follows.
