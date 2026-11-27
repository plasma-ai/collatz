---
name: problems/class_transposition_groups/kourovka_21_74_ct_decidability
title: "Kourovka 21.74: decidability of block systems and finite cycles in CT(Z)"
desc: |
  Kohl's problem 21.74 (Kourovka Notebook, 2026): is it decidable whether an
  element of CT(Z) permutes a nontrivial residue-class partition, has only
  finite cycles, or has none? Open; a candidate lead proposes a route to (b).
tags:
- collatz_computation
status: open
claim: none
parts:
- partition
- finite_cycles
- no_finite_cycles
created: 2026-10-07T04:31:28Z
updated: 2026-11-25T05:07:12Z
---

# Kourovka 21.74: decidability of block systems and finite cycles in CT(Z)

[[problems/class_transposition_groups/_index|..]]

***

**Statement.** For integers 0 ≤ r < m let r(m) be the residue class
{r + km : k ∈ Z}; for two disjoint residue classes r_1(m_1) and r_2(m_2) the
class transposition τ_{r_1(m_1),r_2(m_2)} is the involution of Z that
interchanges r_1 + km_1 with r_2 + km_2 for every k and fixes every other
integer, and CT(Z) is the group they generate (the notebook's 17.57). An
element is given as a word in class transpositions, the corpus's reading of
the input; the print says only "a given element". Problem 21.74 (S. Kohl,
21st issue) asks whether it is algorithmically decidable whether a given
g ∈ CT(Z) (a) permutes a nontrivial partition of Z into residue classes, (b)
has only finite cycles, (c) has no finite cycles;
[[../library/kourovka_2026_notebook_unsolved_problems_group_theory/problem_21_74|the
problem page quotes it as posed, with the definitions and the caveat that the
print does not say the partition in (a) is finite]]. The three questions are
the page's parts `partition`, `finite_cycles` and `no_finite_cycles`, which a
partial claim names under `settles`.

**Standing.** Open. No claim page is recorded, so the frontmatter carries
`status: open`, `claim: none`, the standing zero claims derive. The notebook's
current arXiv version, v50 of 2 November 2026 (read 2026-11-25), still lists
the problem as unsolved, with no comment or solution (page 190), in the text of
v47 (page 188 there), and so do v48 and v49; the corpus holds no prior work
that settles (b) or (c). Beside it, 21.73 is open and 21.75 is marked solved:
the notebook cites Iskra's 2026 preprint, whose
[[../library/iskra_2026_groups_class_transpositions_prescribed_prime_divisors_moduli/theorem_5_2|Theorem
5.2 shows that CT_{P1}(Z) and CT_{P2}(Z) generate CT_{P1 ∪ P2}(Z) for any sets
of odd primes]] (unrefereed, claims checked), and a simplified solution by
Kohl (not read); that generation identity settles none of the questions here.
Under the finite-partition reading, (a) is Σ^0_1, (b) is Π^0_2 and (c) is
Π^0_1, the corpus's own analysis. Both answers to (b) and (c) occur among
products of two class transpositions (Kohl's computed table), so (b) is not
the torsion problem. On that family the torsion side is described by Iskra's
answer to 18.48:
[[../library/iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_6_4|its
Theorem 6.4 characterizes infinite order by a condition on words of length 7]]
and
[[../library/iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_7_1|its
Theorem 7.1 bounds finite orders by divisors of 840]] (unrefereed, claims
checked). A product of finite order has only finite cycles, but Kohl's table
also has products of infinite order with only finite cycles, so neither theorem
says which products have only finite cycles, and neither answers (b) or (c) on
that family.

## Project claims and leads

[[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|The
ct_cycle_finiteness_fence lead (candidate) proposes to make (b) undecidable
already on CT_{2,3}(Z) by compiling complete bijective reversible two-counter
machines into permutations of Z whose cycles copy the machine's orbits, with
Kari–Ollinger's Theorem 3 as the source theorem, and to reach (c) only through
an unbuilt construction in CT_{2,3,7}(Z); two provisional premises are
unproved and nothing is verified]].
[[research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|The
hardness_frontier_register records the route as its prospective bijective
fence, row (iv), beside the Conway and Kurtz–Simon fences on the non-injective
family]]. [[problems/collatz/collatz_1932_permutation/_index|Collatz's 1932
permutation]] is the instance of (b) Collatz posed, and
[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kourovka
18.47]] is the notebook's neighboring question on three-generator subgroups.
No project claim card concerns the problem.

## Sources

[[../library/kourovka_2026_notebook_unsolved_problems_group_theory/_index|The
notebook card (arXiv v47 to v50 read at this entry)]];
[[../library/kohl_2010_residue_class_simple_group/_index|Kohl 2010 (CT(Z)
simple, not finitely generated)]] and
[[../library/kohl_2017_collatz_groups/_index|Kohl 2017 (CT_P(Z) finitely
generated for finite P; the Collatz group G_T)]];
[[../library/kohl_2011_cycle_structure_products_two_class_transpositions/_index|Kohl's
preprint on products of two class transpositions]];
[[../library/iskra_2026_finite_orders_products_two_class_transpositions_divide_840/_index|Iskra's
preprint answering 18.48]] and
[[../library/iskra_2026_groups_class_transpositions_prescribed_prime_divisors_moduli/_index|Iskra's
preprint answering 21.75]];
[[../library/kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|Kari–Ollinger
2008, Theorem 3, the source theorem]] with
[[../library/belk_bleak_2017_undecidability_torsion_brin_thompson_2v/theorem_1_1|Belk–Bleak
2017, Theorem 1.1, the compact model]]; and the nearest print on permutations,
[[../library/lehtonen_2009_undecidable_permutation_natural_numbers/theorem_1|Lehtonen
2009, Theorem 1]], which does not reach CT(Z).
