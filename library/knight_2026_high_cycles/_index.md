---
name: knight_2026_high_cycles
title: "Knight (2026): Collatz High Cycles Do Not Exist"
desc: |
  Knight (HAL v1, 2023): the high-cycle statement, fixed-(k, x)
  definitions, and the trivial-cycle boundary at (k, x) = (2, 1).
tags: []
sources: []
license: CC-BY-4.0
created: 2026-07-25T02:24:57Z
updated: 2026-10-07T20:08:07Z
---

# Knight (2026): Collatz High Cycles Do Not Exist

[[_index|..]]

[[knight_2026_high_cycles/knight_2026_high_cycles.pdf|knight_2026_high_cycles.pdf]]: ...

[[knight_2026_high_cycles/theorem_5_4|theorem_5_4]]: Knight's Theorem 5.4: the printed high-cycle exclusion, its fixed-length
and odd-term-count definitions, and the trivial-cycle boundary at (2, 1).

***

## Source

[[knight_2026_high_cycles/knight_2026_high_cycles.pdf|knight_2026_high_cycles.pdf]] is the canonical source.

The copy's retrieval date was not recorded. Held as
[knight_2026_high_cycles.pdf](knight_2026_high_cycles.pdf): 452,798
bytes. Page 1, the HAL cover sheet, prints "Distributed under a Creative
Commons CC BY 4.0 - Attribution", quoted as printed: the Creative Commons
Attribution 4.0 license (https://creativecommons.org/licenses/by/4.0/).

## Digest and reading status

Kevin Knight, *Collatz High Cycles Do Not Exist*. The held copy is the
[HAL hal-04261183v1 preprint](https://hal.science/hal-04261183v1): the cover
records submission on 26 October 2023, while printed page 1 is dated
23 September 2023. The file has ten PDF pages, including the HAL cover.
Printed page 1 is PDF index 1 (file page 2). The earlier catalog citation
to Discrete Math. 349(3), 2026 is retained as bibliographic context; the
journal edition and its numbering have not been inspected here.

The source uses the shortcut map T. Its introduction orders rational cycles
with **both length k and odd-term count x fixed**, by their smallest members:
the circuit contains the least such minimum, and the high cycle contains the
greatest (printed page 2, PDF index 2). Fixing only the number of odd terms,
as in the abstract, omits the length parameter explicit in this definition.
The principal exclusion is
[[knight_2026_high_cycles/theorem_5_4|Theorem 5.4 (Main result), with its definitions and trivial-cycle boundary]],
printed page 8, PDF index 8 (file page 9).

Read status: **claims checked**, limited to the statement line of Theorem 5.4
and the definitions it uses; the rest of the paper is unread. Inspected
material comprises the cover for identity; printed pages 1–2 for the map and
cycle ordering; selected passages of page 3 for parity vectors, Equation (2.1),
positive terms and the restriction to aperiodic vectors; the opening circuit
definition on page 4; Definition 4.1 on page 5; the opening sentence of
page 6, which calls the vector of Definition 4.1 the (upper) Christoffel word;
and the statement line of Theorem 5.4 on page 8. These are seven distinct
content pages, with partial coverage on pages 3–6 and 8. Source proofs have
not been read or verified. Theorem 5.4's line supplies no explicit
nontrivial-cycle qualifier, although the introduction names the trivial cycle
1–2–1. At (k, x) = (2, 1), Equation (2.1) gives the members 1 and 2 for the
parity vectors 10 and 01, so the only such cycle is 1–2–1, which is then both
the circuit and the high cycle; an import of the theorem carries the exception
(k, x) = (2, 1) that the source states for circuits. That boundary was
recorded as unresolved until 2026-10-07, when the computation at (2, 1) was
added here and on the result page.

The paper is named prior art for
[[../wiki/theory/g0_cycles/L375_c1_kernel/_index|L375's stated novelty comparison]].
That comparison cites Theorem 5.4 for the statement that no high cycle
consists of integers and records that its correspondence with a
positive-cycle balanced-necklace exclusion at eligible abelianization has not
been established. The source itself calls the vector of Definition 4.1 the
well-known (upper) Christoffel word, citing Berstel et al. (printed page 6);
the results connecting that word to the fixed-(k, x) high cycle are unread,
and the reading neither establishes the correspondence nor audits L375's
novelty. The high-cycle statement is not recorded as a proof dependency. The
broader literature pass associated with
[[../wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411's previously recorded literature obligation]]
remains open.

Lemma 3.3 (printed page 4), attributed to Ellison, is the intermediate
linear-form floor that L428's dlog_linear_forms_trichotomy route declines to
consume. Its statement line gives 2^k − 3^x > 2.56^x for integers k and x
with x > 17; its proof uses k > x log₂ 3 from the positive-cycle context, and
the last step of its printed chain, 1.8^(x log₂ 3) > 2.56^x, fails as
printed, since 1.8^(log₂ 3) ≈ 2.539 < 2.56. The statement line and the chain
were compared on the page image; the lemma lies outside the claims-checked
scope above, and nothing of it is consumed.
