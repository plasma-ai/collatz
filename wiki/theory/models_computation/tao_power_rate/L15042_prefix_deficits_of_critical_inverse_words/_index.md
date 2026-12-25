---
name: theory/models_computation/tao_power_rate/L15042_prefix_deficits_of_critical_inverse_words
desc: |
  At the limiting frequency every infinite inverse walk
  at a typical ternary root incurs a deficit at least of
  cube root order along a subsequence.
tags: []
sources:
  - "M. Fang and O. Zeitouni, Consistent minimal displacement of branching random walks (2010), Theorem 1 of arXiv:0912.1392v1"
  - "B. Jaffuel, The critical barrier for the survival of branching random walk with absorption (2012), Theorem 1.2, DOI 10.1214/11-AIHP453"
id: L15042
statement: |
  Let p be the positive root of H_2(p)=p log_2(3), and
  ell=ln(3p/(1-p)), c=pi^2 p(1-p)/(2 ell), A=(3c)^(1/3),
  B=(3/2)(6c)^(1/3). At a Haar random ternary unit use
  z -> 2z or (2z-1)/3, staying a unit. Let D_j=pj-J_j
  where J_j counts moves of the second kind. For 0<=a<A
  the probability of some n-step walk with all D_j<=a n^(1/3)
  is <=exp(-ell(A-a)n^(1/3)+o(n^(1/3))). For 0<=a<B and some
  d,k>0 the probability of some n-step walk with all
  D_j<=a j^(1/3)+d n^(1/3) is <=exp(-k n^(1/3)) eventually.
  Almost surely every infinite walk has limsup D_j/j^(1/3)
  at least B. [map: inverse]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# theory/models_computation/tao_power_rate/L15042_prefix_deficits_of_critical_inverse_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15042_prefix_deficits_of_critical_inverse_words/_proof|_proof]]: Count words by an independent walk weighted at its final
step. Use the first exit from a narrowing interval.

***

**Even the best legal path at a typical root falls behind
the limiting count by at least cube root order.**

## Statement

Let $p,\ell,c,A,B,D_j$ be as in the statement. Minimize the
maximum of $D_j$ over $0\le j\le n$ among legal words of
length $n$ and call the answer $L_n$. At almost every
ternary unit

$$
 \liminf_n L_n/n^{1/3}\ge A,\qquad
 \limsup_j D_j(w)/j^{1/3}\ge B
$$

for every infinite legal word $w$. The probability estimates
also hold for the limiting proportion among positive odd integers
prime to three at each fixed horizon. Take the limit over roots
before the limit over horizons.

## Standing

[[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
gives infinite words at frequency $p$ at every root. The proof
here uses only the measure of the legality set for a single
word. The almost sure conclusions give no bound at a specified
positive integer.

**Dependency roles.** The constants occur in earlier work
of [Fang and Zeitouni](https://arxiv.org/abs/0912.1392v1)
and [Jaffuel](https://doi.org/10.1214/11-AIHP453) for
branching random walks. The theorem statements were checked
for the comparison. Neither branching theorem is an input.
The mean of the arithmetic count has the required walk
representation without independence of branches.

## How to verify

See `ph_prefix_deficit` and `ph_tube` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Apply confinement before the first exit, with the tilt
evaluated at the exit. Keep both curves separated until
after the limit in the horizon.

## Roadmap

The proof gives lower bounds. Sharpness for this tree
remains open.
