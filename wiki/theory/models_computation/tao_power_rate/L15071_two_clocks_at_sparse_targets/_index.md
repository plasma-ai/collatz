---
name: theory/models_computation/tao_power_rate/L15071_two_clocks_at_sparse_targets
desc: |
  A summable sequence of square roots of octave fractions
  lets first entry into an infinite set retain both clocks
  and the quotient criterion.
tags: []
sources: []
id: L15071
statement: |
  For T(2x)=x,T(2x+1)=3x+2 allow m_a sites per
  [2^a,2^(a+1)) with integer 0<=m_a<=2^a.
  If sum_a sqrt(m_a/2^a) is finite then for every
  fixed allowed set A meeting the integers prime to 3
  the conditional local law of L15067 and both errors
  and the uniformity criterion in L15068 hold with
  R=1, v=log2 X. The label law including misses always
  converges in total variation under the sum condition.
  When the sum diverges even this last assertion fails
  for some allowed A.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13806, L14158, L15067, L15068]
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15071_two_clocks_at_sparse_targets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15071_two_clocks_at_sparse_targets/_proof|_proof]]: Use the first label law to truncate before conditioning.
On the fixed scale the joint measures of mark and label
are Cauchy in total variation.

***

**One may use the squares as targets or prescribe the
number of targets separately in each octave.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. For
each $a\ge0$ fix an integer $0\le m_a\le2^a$. A set is
allowed if it contains at most $m_a$ sites of $[2^a,2^{a+1})$
for each $a$. The condition
$$
                   \sum_a\sqrt{m_a/2^a}<\infty
$$
is necessary and sufficient for every fixed allowed set
to give a limiting law of the first visited site in total
variation for uniform starts through $X$. Include a symbol
for a miss.

Under this condition, any allowed set $A$ containing an
integer prime to three has positive limiting entry
probability. Given a hit the joint local approximation of
[[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]] holds with $F=A$, $R=1$ and
$v=\log_2 X$. In particular $B=-\log_2(yD)$ given site $y$.
The two discrepancies of [[theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_index|L15068]]
have the same formulas with these conventions. Each tends
to zero exactly when $\ell\to\infty$.

## Standing

The sharp condition for labels is [[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]].
[[../library/freund_2026_delayed_parity/clocks|Freund]]
applies truncation to sparse sets of size
$O(X\exp(-(\ln X)^\alpha))$, $0<\alpha<1$.
We also use the closed null sets of [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].

## How to verify

Read `clock_sparse` in
`paper/parts/p04_backward_tree/arrival_profiles.tex`.
The condition concerns every set under the allowances.
For a single fixed set tightness of the first site with
positive limiting hit probability suffices.

## Roadmap

For a varying target set there need not be a common
limiting mark law, even after centering.
