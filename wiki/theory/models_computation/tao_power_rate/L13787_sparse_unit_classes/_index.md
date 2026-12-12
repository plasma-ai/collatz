---
name: theory/models_computation/tao_power_rate/L13787_sparse_unit_classes
desc: |
  Full convergence is equivalent to the existence of limits
  of unweighted word frequencies at every fixed precision.
  A single sparse residue class at growing precision also suffices.
tags: []
sources: []
id: L13787
statement: |
  On all binary words of length n=128K put P=sum_i 3^(l-i) 2^b_i
  for the l one positions b_1<...<b_l numbered from zero.
  Put L=2^(125K). For 1<=k<=K and a unit a modulo 3^s count
  words satisfying P=2^n+3^k t mod 2^(n+1) with 1<=t<=L and
  -2^(2k-n)t=a mod 3^s. Write p(K,k,s,a) for twice the count
  divided by L, and p(k,s) for the vector p(k,k,s,.) on units.
  Each of the following is equivalent to all positive integers
  reaching 1. (i) p(k,s) has a limit for every fixed s>=1.
  (ii) For each such s the lower limit of the mean over k<=M
  of the l1 distance between p(k+1,s) and p(k,s) is zero as
  M tends to infinity. (iii) With K=8*3^(s-1), the lower limit
  as s tends to infinity of min_a sum_(k=1)^K p(K,k,s,a) is zero.
  Under convergence this last minimum tends to zero.
  [map: odd return S]
status: proved
tier: 0
depends_on: [L13786]
created: 2026-12-12T06:52:24Z
updated: 2026-12-12T06:52:24Z
---

# theory/models_computation/tao_power_rate/L13787_sparse_unit_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_proof|_proof]]: The joint real and ternary law is singular by disjoint
translates. A missed orbit would rotate a positive mass
through every unit class at a positive rate.

***

**One can ask just for the existence of limits of unweighted
word frequencies. Their values need not be specified.**

## Statement

Take $K\ge1$, $n=128K$ and $L=2^{125K}$. For every binary
word of length $n$ with $l$ ones at $0\le b_1<\cdots<b_l<n$
put
$$
                       P=\sum_{i=1}^l3^{l-i}2^{b_i}.
$$
For $1\le k\le K$ and $a$ in the units $D_s$ modulo $3^s$,
$s\ge1$, count words with
$$
 P\equiv2^n+3^k t\bmod 2^{n+1},\quad 1\le t\le L,\qquad
                 -2^{2k-n}t\equiv a\bmod 3^s.                 \tag{1}
$$
Use modular inverses for negative exponents. Write $p(K,k,s,a)$
for twice this count divided by $L$. Put
$p(k,s)=(p(k,k,s,a))_{a\in D_s}$.

The following four assertions are equivalent.

1. Every positive integer reaches 1.
2. For each fixed $s$, $p(k,s)$ has a limit as $k\to\infty$.
3. For each fixed $s$,
   $$
   \liminf_{M\to\infty}\frac1M\sum_{k=1}^M
                    \|p(k+1,s)-p(k,s)\|_1=0.                   \tag{2}
   $$
4. With $K=8\cdot3^{s-1}$,
   $$
   \liminf_{s\to\infty}\min_{a\in D_s}
                         \sum_{k=1}^K p(K,k,s,a)=0.            \tag{3}
   $$

More precisely let $q$ be the mass of the odd starts missing
1 under the probability $\pi(z)=2f(z)$ of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
For the minimum $m_s$ in (3),
$$
        2q/3\le\liminf_s m_s\le\limsup_s m_s\le8q/3 .
$$

## What it says

In (3) every word is counted at most once across all depths
and classes. The least nonnegative residue of $P-2^n$ must be
$3^k t<2^n$. Since $3\nmid t$, the residue fixes $k,t$ and $a$.
Also $2^n\equiv1\bmod3^s$ in this test. Thus it suffices to
find one class with $o(L)$ words along any sequence of growing
precisions. Its label may vary. The average count per unit
class is asymptotic to $4L/3$.

## What it does not give

No estimate here makes a class sparse unconditionally. Controlling
the total count gives an upper bound of order $L$ for the smallest
class. The proof needs a saving over that order.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the real density and its odd grid sums. Here we retain
the ternary coordinate of the same random series. Singularity
at every positive odd integer turns the drift of an exceptional
orbit into fluctuations at a fixed finite precision.

**The search behind this comparison.** Searches of the ledger,
theory, research and library covered solenoids, singularity
against Haar measure, angular distributions and sparse classes.
The comparison is confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI. The tests distinguish
full convergence from either an extra cycle or an escaping orbit.

## How to verify

Check the disjointness argument for the two affine branches,
the grid inversion with unreduced denominators, the common
length in (1) and the lower bound when the precision grows.

## Roadmap

- [x] Reduce full convergence to regularity at fixed precision.
- [x] Give a test using just one sparse unit class.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the required saving for one class.
