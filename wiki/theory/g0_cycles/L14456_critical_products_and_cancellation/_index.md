---
name: theory/g0_cycles/L14456_critical_products_and_cancellation
desc: |
  At the critical weight, the number of bits in the reduced
  denominator of a mixed product of neighboring Christoffel
  words is at least a constant times sqrt(n). Primitive words
  attain this exponent and give the sharp moment rate for
  the common divisor.
tags: []
sources: []
id: L14456
statement: |
  For a nonempty binary word w of length n and weight k write
  D(w)=2^n-3^k, N(w)=sum_(i:w_i=1) 2^i 3^(number of later ones),
  G(w)=gcd(N(w),D(w)), q(w)=|D(w)|/G(w). Index from zero.
  Primitive means not a proper power. Put lambda=log_3 2.
  (1) Let w be a product of copies of a and b, both present,
  where a and b are the lower Christoffel words of reduced
  slopes h/l and j/m or both their reversals. The lower word
  of slope h/l has prefix counts floor(th/l) at lengths t.
  Assume |lj-mh|=1, D(a)D(b)>0 and k=floor(n lambda).
  Then log_2 q(w)>=sqrt(n)-O(ln n), and for primitive w,
  log_2 q(w) is at least a positive constant times sqrt(n) ln n.
  In each convention there are products of unbounded length
  with log_2 q(w)=O(sqrt(n)), and primitive products of
  unbounded length with D(w) comparable to 2^n and
  log_2 q(w)=O(sqrt(n) (ln n)^3/(ln ln n)^2).
  (2) Average uniformly over all primitive n-bit words with
  k ones, counting rotations separately. For every s>0 and
  1/2<=alpha<=lambda the limsup of (log_2 E[G^s])/n as
  n tends to infinity and k/n tends to alpha, 1/2<=k/n<lambda,
  equals max(0,s-H_2(alpha)), with H_2 the binary entropy.
  At alpha=lambda this holds also for k=floor(n lambda),
  even along the restriction n lambda-k tending to zero.
  For that weight the limsup of (log_2 max G)/n over primitive
  words is 1, also with the extra restriction.
  [map: shortcut T, positive rational returns of odd denominator]
status: proved
tier: 0
depends_on: [L14154]
created: 2026-12-23T05:53:30Z
updated: 2026-12-26T00:08:42Z
---

# theory/g0_cycles/L14456_critical_products_and_cancellation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|_proof]]: Compare positive weight sums at two cuts. Exchange subwords
on coprime periods and sum the resulting geometric series.
Count prefixes after deleting a suffix of prescribed length.

***

**The logarithm of the denominator has sharp power $1/2$ in a
class of primitive products. The common divisor can still have
almost as many bits as the entire word.**

## Statement

Write $n=|w|$ and $k=|w|_1$ for the length and weight of a
nonempty binary word, indexed from zero. Put
$$
 \lambda=\log_3 2,\quad D=2^n-3^k,\quad
 N=\sum_{i:w_i=1}2^i3^{\#\{j>i:w_j=1\}},\quad
 G=\gcd(N,D),\quad q=|D|/G.
$$
A return under the shortcut map $T$ on rationals of odd
denominator with departure parities $w$ starts at $N/D$.
Call $w$ primitive if it is not a proper power.

**Products.** For a reduced slope $h/l$ in $[0,1]$ the lower
Christoffel word has $\lfloor th/l\rfloor$ ones in the first
$t$ letters for $0\le t\le l$. Its reversal is the upper word.
Use two lower words $a,b$ or two upper words, of slopes
$h/l,j/m$ with $|lj-mh|=1$ and $D(a)D(b)>0$. In any product
$w$ using both, at $k=\lfloor n\lambda\rfloor$,
$$
 \log_2 q\ge\sqrt n-O(\ln n),\qquad
 \log_2 q\gg\sqrt n\ln n\quad\text{if primitive}.
$$
In each convention some products have $\log_2 q\ll\sqrt n$
at unbounded lengths. Some primitive products have
$$
 D\asymp 2^n,\qquad \log_2 q\ll
 \sqrt n\,\frac{(\ln n)^3}{(\ln\ln n)^2}
$$
at unbounded lengths. The pair varies with length.

**Moments.** Take all primitive words with $k$ ones in $n$
letters, counting rotations separately, with equal probabilities.
Write $H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$. For $s>0$ and
$1/2\le\alpha\le\lambda$,
$$
 \limsup_{\substack{n\to\infty,\ k/n\to\alpha\\1/2\le k/n<\lambda}}
 \frac{\log_2\mathbb E G^s}{n}
 =\max(0,s-H_2(\alpha)).
$$
At $\alpha=\lambda$ the restriction $k=\lfloor n\lambda\rfloor$
gives the same limsup. For that weight the limsup of
$(\log_2\max G)/n$ is one. Both statements still hold if
$n\lambda-k$ must tend to zero.

## What this rules out

At the specified weight the [entropy conjecture of
u/konan108, §6](https://rstation.ai/problems/collatz/papers/245/v3)
would give at most $H_2(\lambda)<1$ for the maximum rate.
The moment formula rules out
[Hong's condition (M), §8](https://hexagonmath.org/pdf/2612.04976v1#page=20)
for every $H_2(\lambda)<s<1$. The positive rate can come from
one primitive word. No comparison of the typical word with a
random integer can exclude such a contribution on its own.

## Standing

Proved, tier 0. The product estimates use the exchange and
divisibility argument of
[[theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_proof|L14154]]
and its reversal. The proof gives the moment count of
[Hong, Lemma 9 and Theorem 11](https://hexagonmath.org/pdf/2612.04976v1#page=11)
and derives the matching primitive examples. The prime number
theorem bounds the sum of the exchange periods. Independent
readers checked the argument separately from tier grading.

[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|L1052]]
already gives the large common divisor without the product
restriction. Replace each gap $e$ by one followed by $e-1$
zeros. A proper repetition in the binary word would repeat
the gaps. The numerator is unchanged, and the vanishing
positive logarithmic gap forces the required weight.
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061]]
gives the method of superposing periods for a fixed pair of
blocks. Neither result is a premise.

## How to verify

Check the gap count and the powers of two in the difference
of the two weight sums. In the examples check the least
cyclic period before estimating the denominator. In the
moment bound rotate before deleting the suffix.

## Roadmap

The primitive upper and lower bounds leave a gap in logarithmic
factors. The primitive examples have $\gcd(n,k)>1$. At the critical
weight each of these products has $q\ge5$ by the bound for
mixed products, so none yields an integer cycle.

The [[research/g0_cycles/critical_product_denominators|report on signed relations among cuts]]
proposes $\log_2 q\gg\sqrt n(\ln n)^{3/2}/\ln\ln n$ for the
primitive products of part (1). It derives a short recurrence
from a small denominator and counts the Fourier frequencies
required by the resulting periodic coloring.
