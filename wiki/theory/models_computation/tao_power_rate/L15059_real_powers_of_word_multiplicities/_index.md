---
name: theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities
desc: |
  The number of words sharing a shifted numerator has
  a Maxwell limit under uniform words and a Rayleigh
  limit under uniform distinct labels.
tags: []
sources: []
id: L15059
statement: |
  For a word of length n and weight q give the offset
  numerator the shift r_q with |r_q| <= A 3^q and
  r_q = r_p mod 3^p for p <= q. Use this integer or
  its residue mod 2^n as label. Let M count occurrences
  and K count the partners of a random word including
  itself. Uniformly at fixed A the probability of K < s
  is O((s/sqrt(n))^a) for 1 <= s <= sqrt(n), 0 < a < 3.
  For p > -2 the limit of n^((1-p)/2) 2^(-n) sum M^p
  over occupied labels is 2 Gamma(1+p/2)/sqrt(pi).
  For p <= -2 the limit is infinite. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135]
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_proof|_proof]]: Estimate small classes with three starting indices at
geometrically spaced times. A change of count table
costs only a binomial atom on the first half.

***

**The power threshold is $-3$ under uniform words and
$-2$ under uniform labels.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$. For a length $n$ binary
word with $q$ ones at $0\le i_1<\cdots<i_q<n$, put
$N=\sum_{j=1}^q 2^{i_j}3^{q-j}$. Fix $A\ge1$ and choose
integers $r_q$ with $|r_q|\le A3^q$ and
$r_q\equiv r_p\bmod 3^p$ for $0\le p\le q\le n$.
Use either the integer $N+r_q$ or this residue modulo $2^n$.
Write $M_z$ for the multiplicity of a label. Let $K$ be
the multiplicity at a uniform word.

For $0<a<3$ and $1\le s\le\sqrt n$,
$$
 \Pr(K<s)\ll_{a,A}(s/\sqrt n)^a .
$$
For every real $p>-2$, uniformly over these shifts,
$$
 2^{-n}n^{(1-p)/2}\sum_{z:M_z>0}M_z^p
 =\mathbb E(K/\sqrt n)^{p-1}\longrightarrow
 \frac{2\Gamma(1+p/2)}{\sqrt\pi}.
$$
For $p\le-2$ the limit is infinite. The limiting density of
multiplicity divided by $\sqrt n$ on $x>0$ is
$4x^2e^{-x^2}/\sqrt\pi$ at a uniform word, $2xe^{-x^2}$
at a uniform occupied label.

## What it says

The choice $r_q=3^q b$ for a fixed integer $b$ counts
distinct rational values of words evaluated at $b$, or
their fractional parts. In either convention the number
is asymptotic to $2^{n+1}/\sqrt{\pi n}$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_index|L13820]]
gives the asymptotic number and the law for uniform
unshifted integer numerators. This result treats shifts,
residues and the singular powers too.

## Standing

The [[../library/freund_2026_ordinary_collatz_trajectories/maxwell|small class argument]]
and [[../library/freund_2026_ordinary_collatz_trajectories/solenoid|prescribed phases]]
are due to Gideon Freund. The article proves the estimates
for compatible shifts and uses only two-path comparisons
for the small classes. [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
is the integral two-path law. We also use the rational
translation version, `eng_pair_lemma`, proved in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.

## How to verify

Read `word_two_laws`, `word_small_classes` and their
proofs in `paper/parts/p02_two_starts/word_values.tex`.
Check that the conditional bound precedes the choice
of the table by the total count. At $p=1$ the sum after
normalization is exactly one.

## Roadmap

The bound for a small class also controls the effect of
changing the phase when a uniform occupied residue is used.
