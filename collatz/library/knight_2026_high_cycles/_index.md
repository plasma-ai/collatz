---
name: library/knight_2026_high_cycles
desc: |
  Knight (HAL v1, 2023): the high-cycle statement, fixed-(k, x)
  definitions, and unresolved boundary.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-07-25T02:24:57Z
updated: 2026-09-11T09:57:33Z
---

# library/knight_2026_high_cycles

[[library/_index|..]]

[[library/knight_2026_high_cycles/knight_2026_high_cycles.pdf|knight_2026_high_cycles.pdf]]: ...

[[library/knight_2026_high_cycles/theorem_5_4|theorem_5_4]]: Knight's Theorem 5.4: the printed high-cycle exclusion, its fixed-length
and odd-term-count definitions, and unresolved boundary qualifications.

***

## Source

[[library/knight_2026_high_cycles/knight_2026_high_cycles.pdf|knight_2026_high_cycles.pdf]] is the canonical source.

The copy's retrieval date was not recorded. Held as
[knight_2026_high_cycles.pdf](knight_2026_high_cycles.pdf): 452,798
bytes, SHA-256
`2b36991f7be84b258fb021dbb93685775eedc545831178a71a9d610248e311a3`. Page 1, the
HAL cover sheet, prints "Distributed under a Creative Commons CC BY 4.0 -
Attribution", quoted as printed: the Creative Commons Attribution 4.0 license
(https://creativecommons.org/licenses/by/4.0/).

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
[[library/knight_2026_high_cycles/theorem_5_4|Theorem 5.4 (Main result), with its definitions and unresolved boundary]],
printed page 8, PDF index 8 (file page 9).

Read status: **claims checked**, limited to the statement line of Theorem 5.4
and the definitions it uses; the rest of the paper is unread. Inspected
material comprises the cover for identity; printed pages 1–2 for the map and
cycle ordering; selected passages of page 3 for parity vectors, Equation (2.1),
positive terms and the restriction to aperiodic vectors; the opening circuit
definition on page 4; Definition 4.1 on page 5; and the statement line of
Theorem 5.4 on page 8. These are six distinct content pages, with partial
coverage on pages 3–5 and 8. Source proofs have not been read or verified.
Theorem 5.4's line supplies no explicit nontrivial-cycle qualifier, although
the introduction names the trivial cycle 1–2–1. Its boundary convention
requires clarification before an unqualified exclusion is imported.

The paper is named prior art for
[[theory/g0_cycles/L375_c1_kernel/_index|L375's stated novelty comparison]].
That comparison calls Knight's result a positive-cycle balanced-necklace
exclusion at eligible abelianization. The correspondence between that language
and Knight's fixed-(k, x) high-cycle definition remains unresolved; the source
reading does not establish a Christoffel equivalence or audit L375's novelty.
The high-cycle statement is not recorded as a proof dependency. The broader
literature pass associated with
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411's previously recorded literature obligation]]
remains open.

The existing limited reading record is unchanged: Lemma 3.3 (the intermediate
linear-form floor) is the statement which L428's dlog_linear_forms_trichotomy
route read closely enough to decline — context-conditioned by the surrounding
cycle argument, one-sided, its printed chain closing only with the unrounded
constant — and consumes nothing from. That lemma has not been re-read as part
of the high-cycle statement coverage above.
