---
name: theory/g2_divergence/L4871_original_word_edit_constraints/_proof
title: "Whole-original constraints on equal-weight parity edits — proof"
desc: "Exact edit formulas, early-prefix and final-digit constraints, and complete-history controls."
tags: []
sources: []
created: 2026-10-27T19:15:00Z
updated: 2026-12-09T08:21:53Z
---

# Whole-original constraints on equal-weight parity edits — proof

***

Use T(x)=x/2 on even integers and (3x+1)/2 on odd integers. A binary
word w of length L and weight s, with ones at zero-based positions k_i,
has carry and affine branch

    C(w)=sum_(i=1)^s 3^(s-i)2^k_i,
    T_w(x)=(3^s x+C(w))/2^L.

The first identity follows by composing the branches. Equating endpoints
for words w,w' of equal length and weight gives exactly

    m=n-sum_i (2^k'_i-2^k_i)/3^i.                       (1)

If m is positive integral, the integral endpoint condition places m in
the unique residue modulo 2^L for w'. One can see this by reversing the
last branch modulo two and then repeating; equivalently,
3^s m+C(w')=0 modulo 2^L determines one residue, and the ordinary
parity map also has one residue for each word. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus w' is actual on m.
Intermediate values are positive because both ordinary branches preserve
positivity. The whole original prefix remains in (1).

## Two necessary arithmetic conditions

Let I be the largest index with k'_I!=k_I. Multiply (1) by 3^I and
reduce modulo three. Integrality requires 2^k'_I=2^k_I modulo three,
so k'_I-k_I is even. Therefore a nontrivial edit made entirely of
unit displacements cannot be integral. For example the actual word 1001
of 13 ends at 8; replacing it with 0110 gives the source 118/9.

If two positive ordinary originals have the same first j parity letters,
they are congruent modulo 2^j. If 0<m<n, their positive difference is
at least 2^j and smaller than n. Hence 2^j<n. Every descent changes a
bit before ceil(log2 n), even if later weights and endpoint clocks differ.
An edit confined to cofinally late bits cannot produce a smaller original.

## All-depth control and a nontrivial positive example

For an integer z known to reach one, define sigma(z)=2s-L from its
first-one history, with L steps and s odd steps. If two such integers
have an equal-length, equal-weight common future, extend that common
endpoint to one. The two extended histories have the same 2s-L. The
cycle 1,2 contributes two steps and one odd, so extensions past the
first occurrence of one do not change this quantity. Therefore their
first-one signatures must agree.

The retained evidence recomputes the complete first-one histories of
1,...,27. It gives sigma(27)=12 (L=70,s=41), whereas
max_(1<=m<27) sigma(m)=0. Thus no smaller positive original has an
equal-clock equal-weight common future with 27, at any depth or edit
size. This is a control on a convergent original, not a counterexample
to a supplier restricted to a hypothetical least divergent H2 original.

For 23547, its first-one word has length 40 and weight 16. The actual
40-step word of 256 has the same weight and endpoint one. Its ordered
odd-letter displacements relative to 23547 are

    8,9,9,10,10,11,11,11,12,12,13,11,7,4,5,2.

Every displacement is positive, and (1) gives delta=23291=23547-256.
Mixed signs are therefore not necessary for an integral paid edit.
The evidence derives both complete words directly from the originals.

## What the price identity does not supply

If x_i=T^k_i(n), A_i=2^k_i/3^i and
S_i=n+sum_(j<i) A_j, the same affine formula gives

    A_i=S_i/(3x_i),
    S_i=n product_(j<i)(1+1/(3x_j)).                   (2)

Divergence of x_i makes the factors tend to one. Bounding the product
requires more than that observation for a free affine history. The
following control concerns this weaker setting; it is not a
counterexample to an estimate using ordinary integrality.

A precise formal control shows why real divergence and bounded runs alone
do not give A_i->0. Set H_i=4+floor(log2 i), x_1=4, and prescribe
x_(i+1)=(3x_i+1)/2^g_i, with g_i=1 when 3x_i+1<4H_(i+1), and
 g_i=2 otherwise. Induction gives H_i<=x_i<=2H_i. No successive gaps
equal one: after one such step x_(i+1)>=(3H_i+1)/2, which is above
(4H_(i+2)-1)/3 since H_(i+2)<=H_i+1 and H_i>=4. Thus prescribed
runs have length at most two and the real values diverge. But (2) gives
log S_i>=c i/log i for some c>0 eventually, so A_i->infinity.
This is a rational affine history whose very first prescribed odd step
starts at the even integer four. It is not an ordinary parity orbit.
Its 512-step exact check preserves that distinction.

With unequal clocks L,L' and weights s,s', the correct comparison is

    m=2^(L'-L)3^(s-s')n
      +(2^(L'-L)C(w)-C(w'))/3^s'.                     (3)

When L'<L, also clear the power of two. Formula (3) reopens a class
that the 27 control does not exclude. Integrality, positivity, original
payment and occurrence on one fixed source remain separate obligations.

The affine identities have signed and quinary analogues; they imply no
convergence by themselves. The 3x-1 inverse cycle 5,7,10 remains a
control on any proposed universally positive descent. All claims about
actual edited words above use ordinary integrality explicitly.
