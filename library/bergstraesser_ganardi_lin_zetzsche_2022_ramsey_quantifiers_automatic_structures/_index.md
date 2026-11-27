---
name: bergstraesser_ganardi_lin_zetzsche_2022_ramsey_quantifiers_automatic_structures
title: "Bergsträßer–Ganardi–Lin–Zetzsche (2022): Ramsey quantifiers over automatic structures"
desc: |
  Directed infinite-clique tests for relations recognized by synchronized
  finite automata, with applications to recurrent reachability and monadic
  decomposability; a source for testing candidate automatic orders.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-10-26T14:18:48Z
updated: 2026-10-26T14:18:48Z
---

# Bergsträßer–Ganardi–Lin–Zetzsche (2022): Ramsey quantifiers over automatic structures

[[_index|..]]

[[bergstraesser_ganardi_lin_zetzsche_2022_ramsey_quantifiers_automatic_structures/bergstraesser_ganardi_lin_zetzsche_2022_ramsey_quantifiers_automatic_structures.pdf|bergstraesser_ganardi_lin_zetzsche_2022_ramsey_quantifiers_automatic_structures.pdf]]: ...

***

Pascal Bergsträßer, Moses Ganardi, Anthony W. Lin and Georg Zetzsche,
*Ramsey Quantifiers over Automatic Structures: Complexity and Applications
to Verification*, LICS 2022. The copy is
[arXiv:2205.09015v3](https://arxiv.org/abs/2205.09015v3), revised
13 February 2023, fetched from the
[versioned PDF](https://arxiv.org/pdf/2205.09015v3). Its TeX source and
arXiv HTML accompany the PDF. The arXiv record, read 2026-10-26,
states [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The source template also carries an ACM copyright setting; the arXiv
edition's explicit license is the term recorded here. The publisher edition
has not been compared.

The paper considers infinite sequences of distinct words whose earlier and
later members satisfy a directed relation. Words are read synchronously,
with the shorter tracks padded at the right. Its word-automaton results
provide an effective route to testing such cliques. The separate treatment
of monadic decomposability distinguishes these regular relations from
finite unions of products of unary languages.

**Read status: unread for mathematical consumption.** The definitions and
the word-case theorem statement in the TeX source were inspected; the proof
and its implementation have not been verified here. No theorem is imported
by this card.

**Prospective use.** Candidate automatic orders for the
[[yolcu_aaronson_heule_2021_automated_collatz/theorem_3_17|mixed-base
termination formulation]] need both a justified well-foundedness test and
decrease on every required transition. This paper is a source for the first
obligation; it supplies no Collatz order or all-transition decrease claim.
