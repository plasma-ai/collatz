---
name: theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words
desc: |
  A power sum determines the integrable densities up to
  order two, with a distinct case for balanced probabilities.
tags: []
sources: []
id: L15044
statement: |
  Take independent words of one fixed positive length t.
  Their common law gives probability p_w>0 to each word w
  of an alphabet of distinct binary words, at least one with
  a one. Put Q_w=3^b_w where b_w counts ones in w, and
  B(q)=sum p_w^q Q_w^(q-1). For the ternary offset in
  L15043, 1<q<=2 and B(q)<1 imply an L^q density. At any
  finite q>1 a density in L^q requires B(q)<=1. Equality
  then forces p_w Q_w=1 for all w. Under this last condition
  a density exists iff the support contains a ball, in
  which case the law is the normalized restriction of
  Haar measure to the support.
  Outside that case the law is singular when B'(1)>=0
  and has an L^q density for some q>1 when B'(1)<0.
  [map: Syracuse offset]
status: proved
tier: 0
depends_on: [L15043]
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words/_proof|_proof]]: Condition on the multiplicities in a long block. At
equality rescale covers at a density point.

***

**The independent words may have different numbers of ones.**

## Statement

Take words and probabilities as in the statement. Use
$X=\sum_j3^{j-1}2^{-s_j}$ on the ternary integers, with
$s_j$ the successive one positions. For $1<q\le2$ a density
in $L^q$ of Haar probability exists exactly when

$$
       B(q)=\sum_w p_w^q Q_w^{q-1}<1
$$

or $p_w Q_w=1$ for every $w$ and the support contains a ball.
In the latter case the law is the normalized restriction of
Haar measure to its support. The inequality $B(q)\le1$ and
the equality restriction are necessary for all finite $q>1$.
The entropy threshold is

$$
 B'(1)=\sum_w p_w\ln Q_w+\sum_w p_w\ln p_w=0.
$$

Negative derivative gives a density of some order above one.
Nonnegative derivative gives singularity apart from the
exception with normalized Haar measure above.

In particular, among $N$ equiprobable words with a common
positive count $b$, a square integrable density exists
when $N>3^b$. The law is singular if $N<3^b$. At equality
apply the finite test in L15043.

## Standing

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]]
gives the conditional moment bound on each revealed label list
outside a null set and the finite test at equal counts.
[[../library/freund_2026_ordinary_collatz_trajectories/rigidity|Freund, RIGIDITY]]
treats an alphabet in which the first two gaps are prescribed
as a pair. The criterion here also covers all compositions
of a common total.

## How to verify

Use `ph_word_density` in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
The examples there use `_composition_counts` in
`paper/checks/elementary_checks.py`.

## Roadmap

The upper restriction $q\le2$ is for sufficiency in the
strict case.
