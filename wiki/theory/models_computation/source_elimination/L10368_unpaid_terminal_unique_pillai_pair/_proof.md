---
name: theory/models_computation/source_elimination/L10368_unpaid_terminal_unique_pillai_pair/_proof
title: "An unpaid original terminal with a unique positive Pillai pair: proof"
desc: "The rank-1820 original is still unpaid when its rank-512 power companion first reaches 1, but the resulting positive terminal equation has only one positive exponent pair."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# An unpaid original terminal with a unique positive Pillai pair: proof

***

Let T be the positive shortcut 3x+1 map. A canonical rank q is a
positive even integer not divisible by 3; its head is q-1.

## One original and its terminal equation

Direct native replay from 1819 reaches 3^11-1 at head clock 14.
From 3^9-1 the first-hit word is

    EOEOEEEEEEOEEOEOEOEEEOOOEOEEOEEE.

It has length 32 and 11 odd letters. If a word has length l,
o odd letters and affine carry B, its value at x is
(3^o*x+B)/2^l. The stated word ends at 1, so

    2^32-3^(9+11)=B-3^11=808182895.                  (1)

At original clock 14+32=46 the upper value is 47942. These
identities and all native parities are replayed in the evidence.

Bennett's Proposition 2.1 (printed page 900), specialized to bases
2 and 3, states that for positive c other than 5 or 13 there is
at most one positive exponent pair in 2^n-3^K=c. Since the
constant in (1) is positive and nonexceptional, and (32,20) is
a positive solution, it is the unique one. The printed Theorem
1.6 is not needed; the library card records why the specialized
Proposition 2.1 is the interface used here.

## Complete finite exclusion of earlier payment

Enumerate every even q with 2<=q<1820 and q not divisible by 3.
For each q, follow q-1 to its first 1 using exact positive integer
arithmetic, preserving its full word and values. All these finitely
many traces terminate; the evidence raises an error if its execution
cap is exhausted, so the cap is not an exclusion premise. Add the
two-cycle values 1 and 2. The resulting union contains the entire
forward orbit of every smaller canonical donor, at every clock.

Compare successive head values from 1819 with this complete union.
The first membership is at original clock 57 and value 5690.
The enumeration also yields the donor rank 1052, whose head 1051
reaches 5690 by the native word

    OOEOOOOOEOOOOEE

of length 15. In particular every original value through clock
46 misses the complete smaller-donor union. The terminal-to-payment
word is

    EOOEEEEOOEO,

which takes 47942 to 5690 in 11 steps. The evidence explicitly
checks the stated words, lengths, values, first membership and
strict donor price; it never infers these facts from cached output.

Thus this is an actual unpaid terminal on one original, but its
positive terminal equation has no second pair. The subsequent
rank-1052 merger proves that the example is compatible with
convergence. It refutes only the proposed universal second-pair
implication.
