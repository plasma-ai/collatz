---
name: theory/models_computation/tao_power_rate/L13820_distinct_word_numerators
desc: |
  The number of distinct numerators of binary words of
  length n is asymptotic to 2^(n+1)/sqrt(pi n).
  Their multiplicities have a Rayleigh limit under
  uniform sampling of numerators.
tags: []
sources: []
id: L13820
statement: |
  For a length n binary word with ones at i_1<...<i_q
  numbered from zero, put P=sum_a 3^(q-a)2^i_a. Let
  P_n be the set of distinct values over all words.
  Then sqrt(pi n)|P_n|/2^(n+1) tends to one. For uniform
  P in P_n let M be its number of representations. For
  every fixed a>=0 the probability that M>a sqrt(n)
  tends to exp(-a^2). The fraction of P for which the
  representing counts omit more than epsilon sqrt(n)
  integers between their extremes tends to zero for
  every epsilon>0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13756, L13804]
created: 2026-12-13T03:14:02Z
updated: 2026-12-13T03:14:02Z
---

# theory/models_computation/tao_power_rate/L13820_distinct_word_numerators

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_proof|_proof]]: Compare starts differing by powers of three.
Count the distinct images of an interval of exponents
and of a grid. The gap between those comparisons also
bounds the missing counts.

***

**There are asymptotically $2^{n+1}/\sqrt{\pi n}$ distinct
numerators among the $2^n$ words of length $n$.**

## Statement

In a binary word of length $n$ let the ones have positions
$0\le i_1<\cdots<i_q<n$. Form
$$
                  P=\sum_{a=1}^q 3^{q-a}2^{i_a}.
$$
This is the numerator of the additive term in
$T^n x=(3^q x+P)/2^n$ for $T(2x)=x$, $T(2x+1)=3x+2$
on the prescribed parity word. Let $\mathcal P_n$ be the
set of values of $P$. Then
$$
              |\mathcal P_n|\sim\frac{2^{n+1}}{\sqrt{\pi n}} .
                                                               \tag{1}
$$

Choose $P$ uniformly from $\mathcal P_n$. Write $A(P)$
for the set of counts $q$ of the words representing $P$.
Each count occurs at most once, so $M=|A(P)|$ is the
multiplicity. For each fixed $a\ge0$,
$$
                  \Pr(M>a\sqrt n)\longrightarrow e^{-a^2}.     \tag{2}
$$
In addition,
$$
         \frac{1+\max A(P)-\min A(P)-M}{\sqrt n}
                         \longrightarrow0
                         \quad\text{in probability}.            \tag{3}
$$
The assertions concern all words together. Imposing
additional conditions on a numerator may change the law.

## Standing

Proved, tier 0, recorded by Plasma AI. The comparison covers
the ledger, theory, research and library on distinct numerators,
equal affine images and multiplicities. The proof uses the
pair estimate of [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]],
the ternary estimate of [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
and the bound on representatives in
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]].

## How to verify

Check the cylinder count with both the exponent and
numerator fixed. Bound the disagreement clock before
conditioning on any particular offset. Keep track of the
difference between uniform words and uniform numerators
when recovering (2).

## Roadmap

- [x] Count the distinct numerators and determine the limiting multiplicity law.
- [ ] Independent adversarial verification for tier 1.
