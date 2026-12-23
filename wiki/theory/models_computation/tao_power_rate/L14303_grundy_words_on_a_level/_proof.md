---
name: theory/models_computation/tao_power_rate/L14303_grundy_words_on_a_level/_proof
desc: |
  Group the positions labeled two. Each ambiguity belongs to
  one such position, so the inverse block estimate applies.
  Then compress the forced halvings and weight the odd steps.
tags: []
sources:
  - "M. Cerdá Bennassar, Crecimiento del árbol inverso de Collatz y multiplicidad de las palabras de Grundy (2026), version 2, section 2 and Problem 7.3."
  - "A. Garcia-Labiad, The exponential growth rate of the full Collatz inverse tree (2026), version 2, Theorem 1.1."
created: 2026-12-22T23:24:04Z
updated: 2026-12-22T23:24:04Z
---

# theory/models_computation/tao_power_rate/L14303_grundy_words_on_a_level/_proof

***

For [[theory/models_computation/tao_power_rate/L14303_grundy_words_on_a_level/_index|L14303]]
## Ambiguous positions

Read from one backwards. Each earlier site contributes an inverse
letter $E$ (double) or $O$ (subtract one and divide by three).
Label two forces $O$, since the label of an even site is either
zero or one. At an odd site above one exactly one of the next
two sites has label zero by the even rule. Thus a zero forces
$E$. An odd site labeled one must have next labels zero and two
in that order. Consequently the only possible ambiguity in the
backwards reading is at the one of a triple $2,0,1$. The initial
zero at the terminal site has no letter.

Fix $L\ge1$. Group the twos by $L$, cutting just before the
next group. Include the initial letters in the first group.
A last incomplete group gives a remainder with at most $2^L$
choices, since each ambiguity belongs to the same group as
its associated two. Fix in each complete group the number of
ambiguous positions assigned $O$. There are at most
$(L+1)^{p/L}$ possible lists.

For a realized list take all actual strings in each complete
group and permit independent choices among them. Every complete
group has fixed counts with $L\le k_i\le 2L$ letters $O$ and at
most $2^L\le3^{k_i}$ choices. No two $O$'s can become adjacent,
even at a cut. The next group begins with a forced $O$, so the
preceding group ends with $E$.

Every actual complete part has integral endpoint from one.
The maximum bound of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof|L14301]]
with weight one gives at most $2^{o_L(p)}$ choices for it.
The bound includes short or empty complete parts by a fixed
factor at any prescribed small exponential rate. Therefore
$$
 1\le m(p)\le 2^L(L+1)^{p/L}2^{o_L(p)}.
$$
Use $2^p$ for the lower bound. Let $p$ and then $L$ tend to
infinity.

## Growth on the two clocks

Write $\lambda=(3+\sqrt{21})/6$, $f(u)=H_2(u)-u\log_2 3$.
Remove the forced halving after each of the $j$ odd departures.
This preserves first arrival because every removed site is at
least four. It is reversible and gives shortcut time $H=p-j$.
Take $t=1/\lambda$, $v=t/(3+t)$. Then $1+t/3=\lambda$ and
$f(v)=(1+v)\log_2\lambda$. By
[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
the number per split is at most
$t^{-j}\lambda^{H+o(H)}=\lambda^{p+o(p)}$. There are at most
$p+1$ splits and $H\ge p/2$. Choose $j$ nearest $vp/(1+v)$.
At target one the constant profile $j/H$ in
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supplies at least $2^{H f(j/H)+o(H)}=\lambda^{p+o(p)}$ first
visits. Use $B(p)\le M(p)\le m(p)B(p)$.

For prescribed $j/H\to u\in(0,1/3]$, use $t=3u/(1-u)\le3/2$ in
the upper bound. The log rate per shortcut step is
$\log_2(1+t/3)-u\log_2 t=f(u)$. The same constant-profile
lower bound applies, and the multiplicity loss is $2^{o(H)}$.
