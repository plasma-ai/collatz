---
name: theory/g2_divergence/L12990_positive_h2_expanding_prefixes/_proof
title: "Proof of L12990"
desc: "Complete author-recorded argument for L12990, with its precise scope."
tags: []
sources: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:21:54Z
---

# Proof of L12990

***

The order of2 modulo3^a is2*3^(a-1). One elementary induction proves
v3(4^(3^j)-1)=j+1: the case j=0 is immediate, and for z=1+3u the factor
z^2+z+1 has3-adic valuation1. The order starts at2 modulo3, and gains a
factor3 at each lift. Since the unit group has that size,2 generates it.
This gives the required exponent h; modulo9 it is2 modulo6, so h>=2 can
be chosen. The quotient m=(2^h+5)/3^(2k) is a positive odd integer.

The initial n=2^(3k)m-5 is at least3. The shortcut word110 acts by

    F(x)=(9x+5)/8, F(x)+5=(9/8)(x+5).

At the j-th block boundary, j<k, the proposed state

    X_(3j)=2^(3(k-j))3^(2j)m-5

is3 modulo8. Its actual next three parities are therefore110. This proves
the word inductively on the same n, and X_(3k)=3^(2k)m-5=2^h. Since
F(x)>x for x>0, block boundaries increase. The intermediate odd steps are
(3x+1)/2 and(9x+5)/4=2F(x), both larger than x. No earlier descent occurs.
Afterwards repeated halving reaches1 and the1,2 cycle.

For an odd positive x, T(x)+1=3(x+1)/2; thus v2(x+1) is exactly the number
of consecutive odd steps starting at x. All runs in the complete word have
length at most2. Every term in the full future envelope is therefore at
most6, and the term at the initial time equals6 since n=3 modulo8.
On the eventual cycle, D(1)=3=3v2(2), so each occurrence of1 is pd with
depth1. This proves the full, infinite-future H2 assertion directly.

The first six k are checked by modular lifting and the actual expanding
prefixes, with the remaining tail certified as a power of two. The exact
parameters h are2,50,266,266,22136,22136. Finiteness of the test is not the
proof of the quantified family.

This family shows why full H2 and a long finite prefix above the original
must not replace global divergence or leastness. It supplies finite exit
certificates; it does not forbid them. It uses actual positive integers,
not an arbitrary sequence of finite lifts.
