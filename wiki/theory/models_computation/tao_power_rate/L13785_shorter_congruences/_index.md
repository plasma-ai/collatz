---
name: theory/models_computation/tao_power_rate/L13785_shorter_congruences
desc: |
  In the balanced count, sqrt(m) ln m ternary digits suffice
  up to an error smaller than every inverse power. For a
  bounded weight any growing number of digits suffices.
tags: []
sources: []
id: L13785
statement: |
  On binary words of length 2m and weight m ending in 00 let
  P=sum_l 3^(m-l) 2^i_l for one positions i_1<...<i_m numbered
  from zero, and D=1-P/4^m. For 1<=j<=m sum over words with
  P=4^m mod 3^j and multiply by sqrt(pi m) 3^j/4^m. Let C(m,j)
  use weight 1/D for D>(3/4)^m and zero otherwise. Let B(m,j)
  use weight 1/max(D,2^(-64)) on all such words. For each A>0
  there is K_A such that both sums equal C(m,m)+O_A(m^(-A))
  uniformly for K_A sqrt(m ln m)<=j<=m. For any j tending to
  infinity with j<=m, B(m,j) tends to rho ln(4/3)/2, where rho
  is the natural density among odd starts of those reaching
  1. Thus a limsup at least ln(4/3)/2 for B at any such depth
  or C at j=ceil(sqrt(m) ln m) is equivalent to full convergence.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13784]
created: 2026-12-12T06:17:25Z
updated: 2026-12-12T06:17:25Z
---

# theory/models_computation/tao_power_rate/L13785_shorter_congruences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13785_shorter_congruences/_proof|_proof]]: The congruence allows rational starts. Their denominators
clear close to the mean time. A cut at that time leaves a
convolution of first visits with an independent gap law.

***

**The ternary modulus in the first-visit test can grow
arbitrarily slowly if we bound the weight.**

## Statement

Take binary words of length $2m$ with $m$ ones and suffix $00$.
Use positions $0\le i_1<\cdots<i_m<2m-2$ for the ones. Put
$$
 P=\sum_{\ell=1}^m3^{m-\ell}2^{i_\ell},\qquad D=1-P/4^m .
$$
For $1\le j\le m$ keep $P\equiv4^m\bmod 3^j$. Write
$$
 C(m,j)=\sqrt{\pi m}\frac{3^j}{4^m}
      \sum_{D>(3/4)^m}\frac1D,\qquad
 B(m,j)=\sqrt{\pi m}\frac{3^j}{4^m}
      \sum\frac1{\max(D,2^{-64})}.
$$
Both sums are over the retained words. The second includes
words with $D\le0$.

For each $A>0$ there is a constant $K_A$ such that uniformly
for $K_A\sqrt{m\ln m}\le j\le m$,
$$
 |C(m,j)-C(m,m)|+|B(m,j)-C(m,m)|=O_A(m^{-A}).                 \tag{1}
$$
In particular $j=\lceil\sqrt m\ln m\rceil$ works for every
fixed power once $m$ is sufficiently large.

Let $\rho$ denote the natural density among odd starts of
those reaching 1. For every $j=j(m)\to\infty$ with $j\le m$,
$$
                   B(m,j)\longrightarrow\tfrac12\rho\ln(4/3).
                                                                    \tag{2}
$$

## What it says

Write $c=\tfrac12\ln(4/3)$. A limit superior at least $c$ for
either sum in the range of (1), or for $B$ in (2), is equivalent
to the Collatz conjecture. For instance in (2) one may take
$j=\lceil\ln\ln m\rceil$ for large $m$. The shorter congruence
retains a superset of the words at full depth. The normalization
adjusts for the number of ternary digits.

## What it does not give

The estimate in (1) compares finite sums. It gives no rate
for reaching the unknown limit. The sharp lower bound remains
open. At slowly growing depths (2) makes no assertion about
the unbounded reciprocal near $D=0$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
uses all $m$ digits. It supplies the estimates for integer
first visits. The reduction here controls the additional
words at a smaller modulus, including the effect of their
real weights.

**The search behind this comparison.** Searches of the ledger,
theory, research and library covered partial ternary congruences,
rational starts and denominator clearance. The comparison is
confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI. The equivalence uses
the density implication on the card of
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]].

## How to verify

Check the rational numerator at each cut, keeping unreduced
denominators. Check the probability bound before conditioning
on the intervening block lengths. Check the factor of two in
the convolution and the treatment of nonpositive starts in $B$.

## Roadmap

- [x] Shorten the congruence with a uniform error bound.
- [x] Give a bounded test for any growing depth.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove a sharp lower bound along an unbounded sequence.
