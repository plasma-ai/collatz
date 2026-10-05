---
name: theory/g2_divergence/div/L169_index_fixed_record_identity/_proof
title: Proof of L169 (index-fixed record identity)
desc: |
  Proof of L169: the telescoped orbit identity 2^{A_k} n_k =
  q^k n_0 + d sum q^{k-1-i} 2^{A_i} by induction, reduction mod
  p^j (seed and high q-powers vanish), division by the unit
  2^{A_k}; the recursion as the one-step case; washout as the
  homogeneous solution q^k 2^{-A_k}. Plus the excluded-atom
  remark: records at k >= 1 never hit d mod p^2.
tags: []
sources: []
created: 2026-07-24T01:37:38Z
updated: 2026-07-24T01:37:38Z
---

# Proof of L169 (index-fixed record identity)

***

Throughout: p is an odd prime, the driver (q, d) has q = p and
d in {+1, -1}, and the odd-step map on odd positive integers is
n_{k+1} = (q n_k + d)/2^{a_k} with a_k = v_2(q n_k + d) >= 1,
A_k = a_0 + ... + a_{k-1}, A_0 = 0. For odd n the value q n + d is
even (odd times odd plus or minus 1), so a_k >= 1 and n_{k+1} is an
odd positive integer (positivity: q n - 1 >= p - 1 > 0). Records:
R_{k,j} = (q n_k + d) mod p^j. Since p | q n_k, every record lies in
the accessible coset {x mod p^j : x == d (mod p)}, which has p^{j-1}
elements. The modulus p^j is odd, so 2 is a unit mod p^j; 2^{-1} is
its inverse.

## The telescoped orbit identity

**Lemma.** For every k >= 0,

    2^{A_k} n_k = q^k n_0 + d * sum_{i=0}^{k-1} q^{k-1-i} 2^{A_i}.   (*)

*Proof.* Induction on k. At k = 0 both sides read n_0 (empty sum).
For the step, multiply (*) by q and add d 2^{A_k}:

    q 2^{A_k} n_k + d 2^{A_k} = q^{k+1} n_0 + d * sum_{i=0}^{k} q^{k-i} 2^{A_i}.

The left side is 2^{A_k} (q n_k + d) = 2^{A_k} 2^{a_k} n_{k+1} =
2^{A_{k+1}} n_{k+1}, which is (*) at k + 1. QED.

## Part (a): the window identity

Fix j >= 1 and k >= j - 1. Take (*) at index k + 1 (so k + 1 >= j)
and reduce mod p^j with q = p: the seed term q^{k+1} n_0 vanishes
(q^{k+1} = p^{k+1} == 0 since k + 1 >= j), as does every summand
with q-exponent k - i >= j. The surviving summands are those with
i >= k - j + 1, and k >= j - 1 makes every such index i >= 0 an
actual summand; substituting m = k - i, they are exactly
m = 0, ..., j - 1:

    2^{A_{k+1}} n_{k+1} == d * sum_{m=0}^{j-1} q^m 2^{A_{k-m}}  (mod p^j).

But exactly, 2^{A_{k+1}} n_{k+1} = 2^{A_k} (q n_k + d). Multiplying
the congruence by the unit 2^{-A_k}:

    q n_k + d == d * sum_{m=0}^{j-1} q^m 2^{-(A_k - A_{k-m})}  (mod p^j),

which is the identity. The exponent A_k - A_{k-m} =
a_{k-m} + ... + a_{k-1} for m = 0, ..., j - 1 involves precisely the
letters a_{k-j+1}, ..., a_{k-1} (m = 0 gives the constant term d),
so R_{k,j} is a function of exactly that window. QED (a).

## Part (b): the cocycle recursion

For any k >= 0, exactly: q n_{k+1} + d = q (q n_k + d) 2^{-a_k} + d
as rationals, and 2^{-a_k} makes sense mod p^j; reducing,

    R_{k+1,j} == d + q 2^{-a_k} R_{k,j}  (mod p^j).

(No index threshold: this is the map's defining relation reduced
mod p^j.) QED (b).

## Part (c): seed washout

Let (S_k) and (S'_k) be two solutions of the recursion
S_{k+1} = d + q 2^{-a_k} S_k mod p^j over the same letter sequence,
with seeds S_0, S'_0. Their difference satisfies the homogeneous
recursion D_{k+1} = q 2^{-a_k} D_k, so

    D_k = q^k 2^{-A_k} (S_0 - S'_0)  (mod p^j),

and q^k = p^k == 0 (mod p^j) for k >= j. Hence any two solutions --
in particular the orbit-true record stream (a solution by (b)) and
the recursion run from an arbitrary seed -- agree identically from
index j on. Records of abstract letter words (a_k >= 1 given, no
integers behind them) are therefore well defined by the recursion
with the convention seed R_0 = d, valid from index j. QED (c).

## Remark: the excluded atom at depth 2

For every k >= 1, R_{k,2} != d mod p^2; equivalently, records from
index 1 on live on p - 1 of the p accessible atoms at depth 2 (and
the excluded atom persists at every depth j >= 2 as the excluded
residue class d mod p^2).

*Proof.* R_{k,j} == d (mod p^2) iff p^2 | q n_k = p n_k iff
p | n_k. For k >= 1, 2^{a_{k-1}} n_k = q n_{k-1} + d == d (mod p),
so n_k == d 2^{-a_{k-1}} (mod p), a unit -- never 0 mod p. (The
seed n_0 CAN be divisible by p; the exclusion starts at index 1.)
QED.

This is load-bearing for consumers of empirical record laws over
windows with k >= 1: the natural reference measure is Haar on the
accessible coset minus the excluded class (support fraction
(p-1)/p of the coset at depth 2).

## Remarks on scope

The identity is pure modular arithmetic over the letter process: it
holds for every orbit of every driver in scope, imposes no
constraint on which letter words occur, and proves nothing about
any orbit's fate. Its role is to make record streams citable --
window-determined, O(1)-computable, and seed-free after j steps.
