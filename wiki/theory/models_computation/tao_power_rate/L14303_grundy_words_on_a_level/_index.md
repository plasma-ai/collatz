---
name: theory/models_computation/tao_power_rate/L14303_grundy_words_on_a_level
desc: |
  Grundy labels along ordinary paths first reaching one retain
  the full exponential count of starts. Even the largest set
  with identical labels has subexponential size.
tags: []
sources:
  - "M. Cerdá Bennassar, Crecimiento del árbol inverso de Collatz y multiplicidad de las palabras de Grundy (2026), version 2, section 2 and Problem 7.3."
  - "A. Garcia-Labiad, The exponential growth rate of the full Collatz inverse tree (2026), version 2, Theorem 1.1."
id: L14303
statement: |
  Use C(x)=3x+1 for odd x and x/2 for even x. Take the M(p)
  positive integers first reaching 1 in p steps. Label 1 by zero.
  At each preceding site label it by the least nonnegative
  integer missing among labels at the next site and, only for
  odd sites, also the site two steps later. Read all p+1 labels.
  The largest multiplicity m(p) of one word is 2^o(p).
  For B(p) distinct words, both B(p)^(1/p) and M(p)^(1/p)
  tend to (3+sqrt(21))/6. Restricting to j odd moves with
  H=p-j and j/H tending to u in (0,1/3], the number of
  distinct words is 2^(H(h(u)-u log_2 3)+o(H)) where h is
  binary entropy in bits.
status: proved
tier: 0
depends_on: [L14148, L14177, L14301]
created: 2026-12-22T23:24:04Z
updated: 2026-12-22T23:24:04Z
---

# theory/models_computation/tao_power_rate/L14303_grundy_words_on_a_level

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14303_grundy_words_on_a_level/_proof|_proof]]: Group the positions labeled two. Each ambiguity belongs to
one such position, so the inverse block estimate applies.
Then compress the forced halvings and weight the odd steps.

***

**Even the most frequent Grundy word at depth $p$ describes
only $2^{o(p)}$ starts.**

## Statement

For the ordinary map $C(x)=3x+1$ on odd sites and $C(x)=x/2$
on even sites let $M(p)$ count positive starts first reaching one
after exactly $p$ steps. At one write zero. From an even site the
allowed move goes to the next site. From an odd site above one
a move can also go two steps forward. At every site above one
write the least nonnegative integer missing among the labels at
its possible destinations. Read the $p+1$ labels in path order.

Let $B(p)$ count the different words and $m(p)$ be the largest
number of starts with a single word. Then
$$
 m(p)=2^{o(p)},\qquad
 \lim_{p\to\infty}B(p)^{1/p}
 =\lim_{p\to\infty}M(p)^{1/p}=(3+\sqrt{21})/6.
$$
If we restrict to paths with $j$ odd moves and $j/H\to u\in(0,1/3]$
for $H=p-j$, the number of different words is
$2^{H(H_2(u)-u\log_2 3)+o(H)}$ with $H_2$ binary entropy.

## Standing

Proved, tier 0. The [proof](_proof.md) answers
[Cerdá Bennassar, Problem 7.3](https://doi.org/10.5281/zenodo.24904316).
The count $M(p)$ has the rate given by
[Garcia-Labiad, Theorem 1.1](https://doi.org/10.5281/zenodo.25461998).
The argument here also derives this rate.

**Dependency roles.** The maximum estimate of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
controls multiplicity at fixed counts in consecutive blocks.
The weighted levels of
[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
give upper bounds on the shortcut clock. Constant profiles in
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supply the lower bounds.

## How to verify

See `ph_grundy_words` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Check the order of the three labels permitting ambiguity. The
ordinary map counts a forced halving after each odd move.

## Roadmap

The exponential rates do not imply a limit for successive ratios
or a positive lower bound for $B(p)/M(p)$.
