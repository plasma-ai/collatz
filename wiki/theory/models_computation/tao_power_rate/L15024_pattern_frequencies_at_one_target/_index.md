---
name: theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target
desc: |
  The residual entropy of a stationary binary law gives the
  maximum exponential count at a single target with prescribed
  pattern frequencies. It also determines each power sum of
  the residue counts above order one.
tags: []
sources: []
id: L15024
statement: |
  Fix a stationary binary law mu and take integer counts
  0<=j_H<=H with j_H/H -> mu[1]. Restrict parity words to
  j_H ones and cyclic pattern probabilities within 1/m
  of mu through length m. As H grows then m grows, the
  maximum log count per step at one positive target prime
  to three tends in both limit senses to R(mu), the mean
  of (h-p log_2 3)_+ over ergodic components of bit entropy
  rate h and one-density p. One can impose first visits
  from starts prime to three to odd targets. Odd starts
  are also possible if j_H>0 eventually. The sum over
  target classes mod 3^j_H of the qth powers of the word
  counts has rate h(mu)+(q-1) R(mu) for real q>=1 fixed.
  [map: positive shortcut T, binary logs]
status: proved
tier: 0
depends_on: [L14301, L15023]
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target/_proof|_proof]]: Average block costs over offsets. For the lower bound
permute the blocks of large information content in a
prefix, then prescribe any one order in the suffix.

***

**The amount of information hidden by the ternary record can
all occur as multiplicity at one suitably chosen target.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. A word of
length $H$ lists the first $H$ departure parities. Its empirical
law repeats it periodically with a uniform initial position.
For a stationary binary law $\mu$ let $U_m$ specify that every
pattern of length at most $m$ has frequency within $1/m$ of its
probability under $\mu$. Write $h_\mu$ for the entropy rate in
bits, $p=\mu[1]$ and
$$
      R(\mu)=\int(h_\nu-\theta\nu[1])_+\,d\tau(\nu),
                     \qquad\theta=\log_2 3,
$$
using the distribution $\tau$ of ergodic components.

Fix $0\le j_H\le H$ with $j_H/H\to p$. Among words satisfying
$U_m$ with exactly $j_H$ ones, count those at a single target
$y$ prime to three. Maximize this count over $y$. The upper
and lower limits of its log divided by $H$, followed by
$m\to\infty$, both equal $R(\mu)$. This holds with or without
the count restriction and even for first visits from starts
prime to three to odd targets. The starts may also be required
odd if $j_H>0$ eventually or the count restriction is absent.

With exact counts let $C_u$ count the words at target class $u$
modulo $3^{j_H}$, with no restrictions on visits or starts.
For every fixed real $q\ge1$ the analogous rate for $\sum_u C_u^q$
equals $h_\mu+(q-1)R(\mu)$.

## Standing

The [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|record identity]]
computes the limiting cost. The
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|inverse block theorem]]
bounds the sum of products at a single target. See
`ph_pattern_rate` and `ph_pattern_powers` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.

## How to verify

At each fixed block length the entropy of the split into two
kinds of block costs up to one bit per block. Use common
intermediate targets for the prefix. Do not rotate the input
and presume that it remains legal at the same target.

## Roadmap

The [[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|maximizers at fixed density]]
give a uniform bound on exceptional pattern counts. No lower
bound here holds at a prescribed root in general.
