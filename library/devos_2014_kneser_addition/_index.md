---
name: devos_2014_kneser_addition
title: "DeVos (2014): Kneser addition theorem"
desc: "Published sumset bound, exact consumed statement and limited reading record."
tags: []
sources: []
license: "reserved"
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:10:20Z
---

# DeVos (2014): Kneser addition theorem

[[_index|..]]

***

## Source and access

Matt DeVos, *A Short Proof of Kneser's Addition Theorem for Abelian Groups*,
in *Combinatorial and Additive Number Theory* (2014), pp. 39-41,
[DOI 10.1007/978-1-4939-1601-6_3](https://doi.org/10.1007/978-1-4939-1601-6_3).
The selected artifact is the three-page
[author-hosted text](https://www.sfu.ca/~mdevos/papers/kneser.pdf).
The publication is also identified by the
[Archive of Formal Proofs bibliography](https://isa-afp.org/entries/Kneser_Cauchy_Davenport.html).
No file of this source is held: no license on record permits redistribution.

## Consumed statement and reading depth

Read status: claims checked. Theorem 1 on p. 1 states the addition bound
for finite nonempty subsets X,Y of an abelian group, using the translation
stabilizer K of their sum:

    |X+Y| >= |X+K|+|Y+K|-|K|.

The hypotheses and display were checked against the page image. The proof
text on pp. 1-3 was read, but a complete independent proof reconstruction
is not claimed and the source proof is not reproduced here. The theorem
is imported as a published premise. No external formal development was run.

[[../wiki/theory/models_computation/L10963_neutral_edit_payer_obstruction/_index|L10963 consumes this bound]] to prove a bounded additive diameter for dense modular edit sets. Its derivation of that consequence is retained with the consumer.
[[../wiki/theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_index|L10967 uses that additive-basis consequence when the editable density decreases]],
with an explicit modulus threshold and cost bound. Its use inherits the
same published-premise and reading qualifications.
