---
name: sun_2004_range_covering_function
title: "Sun (2004): On the range of a covering function"
desc: |
  When the covering function of a finite system of residue classes takes its
  values in one residue class mod m, forces divisibility among the moduli, so
  an exact cover repeats its largest modulus; adds a uniqueness criterion and
  a weighted refinement. Context for the residue-class partitions of Kourovka
  21.74 and the congruence cover of L568's nonlift_congruence_cover route.
tags: []
sources: []
license: reserved
created: 2026-09-05T23:37:39Z
updated: 2026-10-08T16:17:16Z
---

# Sun (2004): On the range of a covering function

[[_index|..]]

[[sun_2004_range_covering_function/corollary_1_1|corollary_1_1]]: Shows that every modulus in a constant covering function divides another
modulus, forcing equality of the two largest ordered moduli.

[[sun_2004_range_covering_function/corollary_1_2|corollary_1_2]]: Excludes every nontrivial residue class from the range when the moduli
maximal under divisibility are distinct.

[[sun_2004_range_covering_function/theorem_1_1|theorem_1_1]]: Forces a modulus n_t to divide another modulus when the covering-function
range lies in one residue class mod m and m n_t does not divide the least
common multiple of the moduli.

[[sun_2004_range_covering_function/theorem_1_2|theorem_1_2]]: Identifies two distinct-modulus residue systems whose covering functions are
congruent modulo an integer not dividing the least common multiple of all
their moduli.

[[sun_2004_range_covering_function/theorem_1_3|theorem_1_3]]: Shows that for a weighted covering function whose least period modulo m is
not divisible by d, either m divides an explicit weighted sum over the
moduli divisible by d, or the residues a_s mod d of those classes take at
least p(d) values, p(d) the least prime factor of d.

***

Zhi-Wei Sun, *On the range of a covering function*, Journal of Number Theory
**111** (2005), no. 1, 190--196,
[DOI 10.1016/j.jnt.2004.11.004](https://doi.org/10.1016/j.jnt.2004.11.004).

The copy read for this card is the seven-page
[arXiv:math/0409279v2](https://arxiv.org/abs/math/0409279v2), identified on its
first page as the final version of 21 September 2004 for the *Journal of
Number Theory*. The result pages below use that version's PDF pagination. The
publisher record establishes the 2005 journal identity; the publisher PDF was
not compared with that v2. The arXiv record carries no license field, so
arXiv's assumed license applies (arXiv:math/0409279), every other right
reserved.

For a finite system $\{a_s(n_s)\}_{s=1}^k$ with $k>1$ and positive integer
moduli $n_s$, where $a(n)$ denotes the residue class $a\pmod n$, the covering
function is

$$
w(x)=\left|\{1\leq s\leq k:x\in a_s(n_s)\}\right|.
$$

[[sun_2004_range_covering_function/theorem_1_1|Theorem 1.1]]
forces a divisibility relation whenever the range of $w$ lies in one residue
class modulo an integer $m$. Its two immediate corollaries treat constant
covering functions and systems whose divisibility-maximal moduli are distinct.
[[sun_2004_range_covering_function/theorem_1_2|Theorem 1.2]]
gives a modular uniqueness criterion for two systems with distinct moduli, and
[[sun_2004_range_covering_function/theorem_1_3|Theorem 1.3]]
refines Theorem 1.1 to integer-weighted covering functions taken modulo an
integer $m$.

When all moduli are distinct, the divisibility-maximal moduli are automatically
distinct, so
[[sun_2004_range_covering_function/corollary_1_2|Corollary 1.2]]
shows that the covering multiplicity $w(x)$ takes values of both parities.

## Compiled scope

The definitions, Theorems 1.1--1.3, Corollaries 1.1--1.2 and Remarks
1.1--1.4 were read on PDF pp. 1--4. The theorem and corollary statements are
restated on the result pages below. Section 2, PDF pp. 4--6, contains the
proofs; they were not reconstructed or independently checked here.

## Results

- [[sun_2004_range_covering_function/theorem_1_1|Theorem 1.1]]
- [[sun_2004_range_covering_function/corollary_1_1|Corollary 1.1]]
- [[sun_2004_range_covering_function/corollary_1_2|Corollary 1.2]]
- [[sun_2004_range_covering_function/theorem_1_2|Theorem 1.2]]
- [[sun_2004_range_covering_function/theorem_1_3|Theorem 1.3]]

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible technique, not a consumed result.
Question (a) of
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka 21.74]]
asks whether a given element of CT(Z) permutes a nontrivial partition of Z
into residue classes. Read as finite, as the problem page reads it, such a
partition into $k>1$ classes is a system whose covering function is
constantly $1$, so by
[[sun_2004_range_covering_function/corollary_1_1|Corollary 1.1]] every
modulus in it divides another and its largest modulus occurs at least twice.
The paper constrains the shape of the partitions question (a) looks for; it
says nothing about which partitions an element of CT(Z) permutes, about cycles
or about decidability. The cover component of
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|L568's nonlift_congruence_cover route]]
licenses anchors by residue classes modulo one certified divisor $m$ of the
period and records designs that partition every offset at multiplicity one,
and the route poses a rung-uniform cover theorem for such designs. With one
modulus the divisibility conditions of
[[sun_2004_range_covering_function/theorem_1_1|Theorem 1.1]] and its
corollaries hold trivially; they would constrain a design that mixed several
moduli. No claim or lead cites the source.
