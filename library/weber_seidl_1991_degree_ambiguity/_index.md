---
name: weber_seidl_1991_degree_ambiguity
title: "Weber–Seidl (1991): Degree of ambiguity"
desc: "Published finite-ambiguity and polynomial-degree criteria; selected statements checked, full proof reconstruction not claimed."
tags: []
sources: []
license: "reserved"
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:10:20Z
---

# Weber–Seidl (1991): Degree of ambiguity

[[_index|..]]

***

## Source and access

Andreas Weber and Helmut Seidl, *On the degree of ambiguity of finite automata*,
Theoretical Computer Science 88 (1991), 325–349. The selected journal edition
is available at [this public scan](https://fmazowiecki.github.io/course/WS91.pdf).
No file of this source is held: no license on record permits redistribution.

## Digest and reading status

Read status: statements checked. Theorem 3.1 (p.333) characterizes infinite
ambiguity by IDA. Theorem 4.2 (p.338), with the definition on p.337,
characterizes polynomial degree by chains of IDA pairs. Each pair has
distinct states and common-label loops and a transition between them.
The source statements and the constructive lower-bound direction were
read; the converse is imported as a published theorem, without a fresh
complete proof reconstruction or independent examination.

[[../wiki/theory/models_computation/L10957_payer_polynomial_degree_transfer/_index|L10957 consumes the maximal-degree criterion]];
[[../wiki/theory/models_computation/L10958_linear_natural_payer_obstruction/_index|L10958 consumes finite ambiguity and degree at most one]].
[[../wiki/theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_index|L10967 consumes integer capped entry degrees and their pumping lower bounds]];
it keeps the same statement-checked standing and imported converse.
[[waldmann_2010_polynomially_bounded_matrix_interpretations/_index|Waldmann's Theorem 7.1 is a secondary pointer]]
whose displayed summary omits the distinct-state condition; that omission
is not adopted here.
