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
updated: 2026-10-07T19:45:23Z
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
the provisional values `status: open`, `claim: none`. The entry carries no
comment or solution in the notebook's v47 (held) or v48 (dated 2026-10-06, read
in its source); the corpus's prior-art check of 2026-10-07 found nothing that
settles (b) or (c). Under the finite-partition reading, (a) is Σ^0_1, (b) is
Π^0_2 and (c) is Π^0_1, the corpus's own analysis. Both answers to (b) and (c)
occur among products of two class transpositions (Kohl's computed table), so
(b) is not the torsion problem.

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
18.47]] is the notebook's neighbouring question on three-generator subgroups.
No project claim card concerns the problem.

## Sources

[[../library/kourovka_2026_notebook_unsolved_problems_group_theory/_index|The
notebook card (arXiv v47 held)]];
[[../library/kohl_2010_residue_class_simple_group/_index|Kohl 2010 (CT(Z)
simple, not finitely generated)]] and
[[../library/kohl_2017_collatz_groups/_index|Kohl 2017 (CT_P(Z) finitely
generated for finite P; the Collatz group G_T)]];
[[../library/kohl_2011_cycle_structure_products_two_class_transpositions/_index|Kohl's
preprint on products of two class transpositions]];
[[../library/kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|Kari–Ollinger
2008, Theorem 3, the source theorem]] with
[[../library/belk_bleak_2017_undecidability_torsion_brin_thompson_2v/theorem_1_1|Belk–Bleak
2017, Theorem 1.1, the compact model]]; and the nearest print on permutations,
[[../library/lehtonen_2009_undecidable_permutation_natural_numbers/theorem_1|Lehtonen
2009, Theorem 1]], which does not reach CT(Z).
