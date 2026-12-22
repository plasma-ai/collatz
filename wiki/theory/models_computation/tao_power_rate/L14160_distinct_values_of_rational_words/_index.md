---
name: theory/models_computation/tao_power_rate/L14160_distinct_values_of_rational_words
desc: |
  At any integer input, apply both shortcut branches freely.
  The fraction of distinct rational values has a Gaussian
  transition in the logarithm of the absolute input, with
  uniform absolute error of order at most n^(-1/6).
tags: []
sources: []
id: L14160
statement: |
  For each integer b and integer n>=1 take all binary words w
  of length n. Starting at b, apply y -> (3^e y+e)/2 over the
  rationals for each letter e in time order, without a parity
  restriction. Write w(b) for the result and rho_n(b) for the
  number of distinct w(b) divided by 2^n. Put theta=log_2 3,
  gamma=1-theta/2 and let Phi be the standard normal distribution
  function. Set F_n(0)=0 and, for b!=0, set
  F_n(b)=Phi((log_2 |b|-gamma n)/((theta/2) sqrt(n))).
  There is an absolute C>0 such that for all these b,n,
  |rho_n(b)-F_n(b)|<=C n^(-1/6). [map: free branches of shortcut T]
status: proved
tier: 0
depends_on: [L14135]
created: 2026-12-22T05:52:36Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14160_distinct_values_of_rational_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14160_distinct_values_of_rational_words/_proof|_proof]]: Separate words with a large homogeneous term by their
counts. For a small term compare paths with a common
random input. Sum failures of agreement in order of
adjusted count and apply the fair binomial estimates.

***

**The fraction of distinct values has a Gaussian transition
at $\log_2|b|=\gamma n$ on the scale $\sqrt n$.**

## Statement

For $b\in\mathbb Z$ and $n\ge1$ take all binary words $w$ of
length $n$. Starting at $b$, apply the rational maps
$y\mapsto(3^e y+e)/2$ in the order of the letters $e$, with
either choice allowed at every step. If the ones have positions
$0\le s_1<\cdots<s_q<n$, the result is
$$
 w(b)=\frac{3^q b+N(w)}{2^n},\qquad
 N(w)=\sum_{i=1}^q 3^{q-i}2^{s_i}.
$$
Put $\theta=\log_2 3$, $\gamma=1-\theta/2$ and let $\Phi$
be the standard normal distribution function. Uniformly in
these integers $b,n$,
$$
 \rho_n(b):=2^{-n}\#\{w(b):|w|=n\}=F_n(b)+O(n^{-1/6}),
$$
where
$$
 F_n(b)=
 \begin{cases}
 \displaystyle\Phi\left(\frac{\log_2|b|-\gamma n}
                              {(\theta/2)\sqrt n}\right)& b\ne0,\\
 0& b=0 .
 \end{cases}
$$

## What it says

Each value counts once, however many words give it. At $b=1$,
the words $00001$ and $01100$ give $(3+16)/32$ and $(9+10)/32$,
so they contribute just one value. The estimate allows the input
to change sign and size with the length.

## What it does not give

The error is absolute. It gives no asymptotic equivalent at
zero. There is no uniform extension to all rational inputs. Take
$b=1/(3^n+2)$. A coincidence at different counts $q,q'$ would
require $3^n+2$ to divide $3^q-3^{q'}$, impossible by size.
At equal counts the offset determines the word, as shown in
the proof. Thus the fraction is one while the normal term
tends to zero.

## What was on file and what is new

At $b=0$ the count is the number of distinct $N(w)$, for which
L13820 gives the sharper equivalent $2^{n+1}/\sqrt{\pi n}$.
The comparison in `paper/parts/front_matter/related_work.tex`,
"Rational values of free words", explains how the example at
one follows from a coincidence of numerators at zero. Here
the estimate covers all integer inputs at once.

## Standing

Proved, tier 0. This is clause (1) of `theorem_k_word_values`
in `paper/parts/front_matter/introduction.tex`. The corresponding
statement definition is `Collatz.Paper.Values.DistinctValues`.
The [proof](_proof.md) derives upper and lower bounds on the
distinct count and combines them following `word_value_bounds`
and `word_value_window` in
`paper/parts/p02_two_starts/word_values.tex`.

**Dependency roles.** The upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
controls disagreement of neighboring paths after conditioning
on their prefixes. The paper's fair binomial estimates bound
the probability of the intervening counts and give the normal
approximation. Both inputs are used as stated.

## How to verify

Check the separation of different counts for each sign of $b$.
Choose the representatives before drawing the random start.
Check that the choice of neighbors depends only on the bits
already read and that changing lifts preserves the terminal
equality test. At zero the middle range is empty.

## Roadmap

The uniform estimate for integer inputs is proved.
