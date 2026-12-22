---
name: theory/models_computation/tao_power_rate/L14161_two_lengths_for_denominator_restricted_words
desc: |
  At x+2^k a divisibility condition on the reduced denominator
  fixes the first k branches. For each positive integer x the limiting
  fractions of distinct values at two suffix lengths
  distinguish reaching one, another cycle and escape.
tags: []
sources: []
id: L14161
statement: |
  Fix a positive integer x. Use T(y)=y/2 on even positive
  integers and (3y+1)/2 on odd ones. For integers k,m>=0 take
  all binary words w of length k+m. Starting at x+2^k apply
  y -> (3^e y+e)/2 over the rationals for each letter e in
  time order with either letter allowed. The empty word acts
  as the identity. Retain w if the reduced denominator of the
  result divides 2^m. Exactly 2^m words are retained. Let
  D_(k,m)(x) be their number of distinct values divided by 2^m.
  Put gamma=1-(log_2 3)/2 and m_k=floor(k/gamma-k^(2/3)).
  As k tends to infinity the pair (D_(k,4k)(x),D_(k,m_k)(x))
  tends to (0,0) if the T-orbit of x visits 1 including time
  zero, (1,0) if it is eventually periodic without visiting 1,
  and (1,1) if it is unbounded. [map: shortcut T and its free branches]
status: proved
tier: 0
depends_on: [L14160]
created: 2026-12-22T05:54:26Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14161_two_lengths_for_denominator_restricted_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14161_two_lengths_for_denominator_restricted_words/_proof|_proof]]: Track the denominator from the first wrong branch.
Apply the Gaussian estimate to the remaining free
letters. Compare the two thresholds with the odd
count on the original orbit.

***

**Two lengths of the free suffix distinguish the three
possible behaviors of a fixed positive start in the limit.**

## Statement

Fix a positive integer $x$. Use $T(2y)=y$, $T(2y+1)=3y+2$
on the positive integers. For integers $k,m\ge0$, take all
binary words $w$ of length $k+m$. At $b=x+2^k$ form $w(b)$
by applying $y\mapsto(3^e y+e)/2$ over the rationals in the
order of the letters $e$, with both choices allowed at every
step. The empty word acts as the identity.

Write $\operatorname{den}$ for the positive denominator in
lowest terms and put
$$
 \mathcal R_{k,m}(x)=\{w:|w|=k+m,\ \operatorname{den}(w(b))\mid 2^m\}.
$$
Then $\#\mathcal R_{k,m}(x)=2^m$. Write
$\gamma=1-\tfrac12\log_2 3$ and set
$$
 D_{k,m}(x)=2^{-m}\#\{w(b):w\in\mathcal R_{k,m}(x)\},\qquad
 m_k=\lfloor k/\gamma-k^{2/3}\rfloor .
$$
For the orbit of $x$ under $T$, counting visits from time zero,
$$
 \lim_{k\to\infty}\bigl(D_{k,4k}(x),D_{k,m_k}(x)\bigr)
 =
 \begin{cases}
 (0,0)&\text{if the orbit visits }1,\\
 (1,0)&\text{if it enters a cycle other than }\{1,2\},\\
 (1,1)&\text{if it is unbounded}.
 \end{cases}
$$

## What it says

The first limit detects a visit to one. The second detects
escape. Both count distinct rational values among words with
the same first $k$ letters. The exact count $2^m$ is the
number of words before equal values are identified.

## What it does not give

Convergence is for each fixed $x$. The limits give no finite
cutoff at which to decide its behavior. They leave open whether
any positive integer misses one.

## What was on file and what is new

L13820 counts distinct numerators at zero. The pair estimate
of L14135 averages over a block of starts. Here the denominator
restriction selects one prefix from a specified orbit, and the
two counts use different suffix lengths at that same prefix.

## Standing

Proved, tier 0. This is clause (2) of `theorem_k_word_values`
in `paper/parts/front_matter/introduction.tex`. The corresponding
statement definition is `Collatz.Paper.Values.TwoLengths`.
The [proof](_proof.md) derives the prefix condition and the
two limits following `word_value_prefix`, `word_value_lifts`
and `word_value_lengths` in
`paper/parts/p02_two_starts/word_values.tex`.

**Dependency roles.** The uniform estimate of
[[theory/models_computation/tao_power_rate/L14160_distinct_values_of_rational_words/_index|L14160]]
applies to all free suffixes at the integer left by the prefix.
The proof derives the comparisons of the odd count with the
two thresholds directly from the shortcut step ratios.

## How to verify

Check divisibility of the full numerator by $2^k$, including
$k=0$ and $m=0$. Check the sign of the shift at the end of
the prefix. At the second length compare the rounding error
and the logarithmic correction with $k^{2/3}$ before dividing
by the square root of the length.

## Roadmap

The exact word count and both limits are proved.
