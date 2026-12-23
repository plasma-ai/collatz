---
name: theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators
desc: |
  One nonzero residue can contain exponentially many
  distinct word numerators even for a modulus above two to
  the word length and a single number of ones.
tags: []
sources:
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem, Acta Arith. 56 (1990), p. 47, Equidistribution Conjecture (4.2a) and (4.2b)."
id: L14300
statement: |
  Let N(w)=sum_{j=1}^k 2^(s_j) 3^(k-j) for a binary word of
  length n and weight k with ones at 0 <= s_1 < ... < s_k < n.
  Set theta=log_2(3), sigma=log_2((1+sqrt(5))/2) and
  a0=(1-sigma)/(1-sigma/theta). Fix a0<a<theta. For every
  sufficiently large n there is an integer M coprime to six
  with log_2 M=a n+O(1) and at least
  c(a) n^(-1/2) 2^(sigma(1-a/theta)n) distinct N(w) in one
  nonzero residue class modulo M, with c(a)>0. The words have
  a common weight and are primitive and pairwise inequivalent
  under rotation. For a=1 the assertion holds on both sides
  of M=2^n.
status: proved
tier: 0
depends_on: []
created: 2026-12-22T22:35:26Z
updated: 2026-12-22T22:35:26Z
---

# theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators/_proof|_proof]]: Repeat a block on either side of a run of ones. Its
coefficient is the modulus. Count blocks under a biased
law and use the run to distinguish rotations.

***

**Both bounds in the Equidistribution Conjecture of Lagarias
fail even at a single weight.**

## Statement

For a binary word of length $n$ with ones at positions
$0\le s_1<\cdots<s_k<n$ let
$$
 N(w)=\sum_{j=1}^k 2^{s_j}3^{k-j}.
$$
Write $\theta=\log_2 3$, $\sigma=\log_2((1+\sqrt5)/2)$ and
$\alpha_*=(1-\sigma)/(1-\sigma/\theta)$.
Fix $\alpha_*<\alpha<\theta$. For every sufficiently large $n$
there is an integer $M$ prime to six with $\log_2 M=\alpha n+O(1)$
and a nonzero residue containing
$$
 \gg_\alpha n^{-1/2}2^{\sigma(1-\alpha/\theta)n}
$$
distinct $N(w)$. We can require one common weight and primitive
words in distinct rotation classes. For $\alpha=1$ we can take
$M$ on either side of $2^n$.

## Standing

Proved, tier 0. See the [proof](_proof.md). The
[[../library/lagarias_1990_rational_cycles/_index|Equidistribution Conjecture]]
on p. 47, (4.2a) and (4.2b), asks for an upper bound
$n^C\max(1,2^n/M)$ for an absolute $C$ on the number of words in
any one class. It allows all weights and counts multiplicities.
Here the exponent $\sigma(1-\alpha/\theta)$ exceeds both zero
and $1-\alpha$.

## How to verify

See `word_value_residues` in
`paper/parts/p02_two_starts/word_values.tex`. In the concatenation
identity take the coefficient of the repeated block as the modulus.
The costs of a one and a zero are one and two respectively.
They account for the golden ratio.

## Roadmap

At weight $k$, cancellation in a rational cycle concerns the
zero class for divisors of $|2^n-3^k|$. The construction has
a nonzero residue and its modulus is not such a divisor.
