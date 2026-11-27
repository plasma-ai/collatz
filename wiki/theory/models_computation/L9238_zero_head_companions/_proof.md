---
name: theory/models_computation/L9238_zero_head_companions/_proof
title: "Proof of the forced-companion equivalence"
desc: "Exact affine constants, reverse guards and the unchanged-original consumer."
tags: []
sources: []
created: 2026-10-28T07:05:32Z
updated: 2026-10-28T07:05:32Z
---

# Proof of the forced-companion equivalence

***

## Affine words and their first letter

In the coordinate \(w=x+1\), the three letters are
\(3w/2\), \((3w+1)/4\), and \((w+1)/4\). Hence every word satisfies

\[
T(x)+1=\frac{3^{a_T}(x+1)+C_T}{2^{b_T}}.
\]

Starting from \(C=0,b=0\), appending \(o,u,p\) updates \(C\) to
\(3C,3C+2^b,C+2^b\), respectively. A word starting with \(u\) or
\(p\) therefore has odd positive \(C\). Every nonempty prefix of the
itinerary of an even input starts this way.

Suppose a guarded inverse word \(G\) of counts \((a_T+e,b_T)\) takes
\(T(-1)\) to \(-1\). Reverse its letters to form a forward word \(W\).
Its endpoint at \(-1\), slope and denominator give
\((a_W,b_W,C_W)=(a_T+e,b_T,C_T)\). It cannot start with \(o\): deleting
that first letter, which fixes \(-1\), would give a numerator
\(C_T/2\) for an integer affine numerator. Thus it starts with \(u\) or
\(p\).

Apply \(G\) instead to \(T(x)\). The affine formula gives the endpoint
\((x+1)/3^e-1\). Over \(\mathbb Z_2\), each inverse letter is defined
because 3 is a unit, and its output has exactly the binary residue required
by its corresponding forward letter. Reversing the path therefore gives
the forced itinerary of this companion, not a freely selected word.

Conversely, the displayed counts for a forced prefix \(W\) give
\(W(x_e)=T(x)\) and \(W(-1)=T(-1)\). Reversing \(W\) on its shadow
path is guarded: each intermediate is an affine forward image of \(-1\)
and hence dyadic. It first hits \(-1\) at the end. Indeed, every nonempty
prefix of \(W\), starting with \(u\) or \(p\), has positive \(C\),
so no earlier shadow value equals \(-1\). This proves the equivalence.

## Ordinary payment

For \(n=2^k w-1\), its first \(k\) literal odd steps end at
\(x=3^k w-1\). The ordinary integer
\(m=2^{k-e}w-1\) is nonnegative and smaller than \(n\). Its first
\(k-e\) odd steps end at \(x_e=3^{k-e}w-1\). Joining the two forced
prefixes proves a literal co-orbit equality with the same unchanged
original \(n\). This proof does not infer ordinary integrality from a
2-adic inverse path; it constructs the ordinary donor first.

## Representation pairs and two false shortcuts

For a representation starting with \(u\), reducing the numerator updates
modulo four gives \(C\equiv3^{a-1}\pmod4\). Replacing that first
\(u\) by \(p\) preserves \((C,b)\) and lowers \(a\) by one.
Conversely every \(p\)-start representation arises this way. Thus, for
a fixed \(u\)-start original, its positive excesses form unions of pairs
\(\{2j-1,2j\}\). They need not form an interval and need not include
\(\{1,2\}\).

For example, \(T=\mathtt{uooppppu}\) has
\((C,b,a)=(8203,14,4)\), and all its attainable ternary counts are
\(\{3,4,7,8\}\). Its first positive excesses are \(3,4\).
For \(\mathtt{upoppppupo}\), the first positive pair is \(5,6\).
The complete finite representation recursion is checked by the evidence.

An affine no-identity argument also cannot forbid every anchored forcing
prefix. The words \(\mathtt{uppu}\) and \(\mathtt{uuoop}\) have the
same \((C,b)=(127,8)\) and counts 2 and 4. Thus every continuation after
that first prefix already has a positive-excess coincidence. This does not
give an affine substitution valid after arbitrary preceding histories.
