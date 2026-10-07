---
name: halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds
title: "Halbeisen–Hungerbühler (1997): Optimal bounds for the length of rational Collatz cycles"
desc: |
  Halbeisen-Hungerbuhler (1997): optimal estimates for the length of a
  rational Collatz cycle in terms of its minimum.
tags: []
sources: []
license: unstated
created: 2026-07-25T02:24:57Z
updated: 2026-10-07T13:04:15Z
---

# Halbeisen–Hungerbühler (1997): Optimal bounds for the length of rational Collatz cycles

[[_index|..]]

[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/equation_2|equation_2]]: Equation (2): the finite binary-word counting function, its source
conventions, and the separate consumer normalization Phi_R.

[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/evidence/_index|evidence/]]: Retained source-examination material and exact inputs.

[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf|halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf]]: ...

***

## Source

[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf|halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf]] is the canonical source.

## Held version and locations

The held PDF has 13 pages and preserves the author-copy title *Optimal bounds
for the length of rational Collatz cycles* and the printed author names Lorenz
Halbeisen and Norbert Hungerbühler. The copy's URL and retrieval date were not
recorded. Held as
[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf](halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf):
216,615 bytes. The file is a preprint rendering that prints no notice, and no
publisher edition is held; the term is unstated. The bibliographic journal range
below is distinct from the pagination visible in this copy: the inspected pages
are numbered 1, 2 and 3. An exact correspondence to individual journal pages has
not been verified.

The counting-function recursion is display **(2)** on printed author-copy
page 2 (PDF page 2, zero-based index 1), in Section 2, “Auxiliary results.”
Its definition context lies on printed pages 1–3 (PDF pages 1–3, indices 0–2):
the real affine maps and rational parity convention on page 1; binary-word sets
and composition order on page 2; and length, the explicit sum (3), concatenation
(4), and one-count on page 3 before Lemma 2. These locations were inspected on
page images. The [canonical equation (2) page](equation_2.md) records the
recursion and definition closure, distinguishing the source counting function
from the consumer normalization. This coverage does not verify a proof or
establish the paper's cycle bounds.

## Digest and reading status

Lorenz Halbeisen and Norbert Hungerbühler, *Optimal bounds for the
length of rational Collatz cycles*, Acta Arith. 78 (1997), 227–239
(author copy; catalog reference: people.math.ethz.ch/~halorenz/publications;
13 pp.). The bibliographic venue, date, journal range and catalog reference
are retained from the source record; the inspected author-copy title page
confirms the title and author names.

**Read status (author record): claims checked for equation (2) and its stated definition
closure only.** The [canonical extraction](equation_2.md) records all three
recursion clauses, binary-word sets, length, one-count, concatenation and
index order, together with the real affine-map and rational-parity conventions.
The adjacent explicit expression (3) is also transcribed. These clauses were
compared with images of printed author-copy pages 1–3. Display (4) supplies
notation context; no separate decomposition result is imported. No source
proof has been checked, and exact journal-page correspondence remains
unverified. The citation establishes a primary location for this recursion,
not an originality or historical-priority claim.

The inspected [consumer excerpts in lopez_stoll_barrier.py](../../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/util/lopez_stoll_barrier.py)
(the opening module docstring and finite-word `phi` routine) use this
recursion as a definitional convention in
L528's gap_b_parity_bit_event evidence. Its $\Phi_R(u)=-\varphi(u)/3^{h(u)}$
is a separate consumer normalization, with $h(u)$ corresponding to source
$n(u)$. The extraction labels the resulting finite-sum conversion separately;
this normalization is not printed in the inspected source packet. This source
reading neither executes the consumer nor checks its infinite-series claims,
López–Stoll fixture fidelity, or proof legs.

## Independent source fidelity

The [retained focused assessment](evidence/verify/equation_2/_index.md)
reports **PASS / refutation-failed** only for the literal finite definitions
and notation in (2)–(3), the stated map conventions, and the expressly
commissioned finite consumer normalization and reindexing. This is a scoped
source-fidelity warrant, with no claim-tier assertion.

The global $\mathbb N$ convention and domain/codomain closure remain
unresolved. Bibliographic venue, date, catalog provenance, total physical page
count, and exact journal-page correspondence were not independently
established. No source proof, cycle result, consumer program correctness,
infinite conjugacy, or Collatz application is accepted by this assessment.

## Catalog context outside this extraction

The following synopsis and other corpus hooks are retained as catalog context;
the definition reading does not check the cycle-bound statements or reassess
those consumers.

The paper studies Collatz cycles over the rationals with odd denominator,
proving optimal estimates for the length of a positive cycle in terms
of its minimum via a sharpened counting-function argument; derives an
improved version of Eliahou's criterion and shows that every integer
cycle not containing 1 has length at least 102 225 496 provided the
conjecture is verified for all initial values x_0 <= 212 366 032 807 211
(abstract and printed page 2), a range the paper states is about 3.3 times
the one verified at its writing (printed page 2; the example is worked in
Section 4.4, printed pages 11–12). Held because the Christoffel inequality TP,
[[../wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411]], is
open with no proof recorded, and its roadmap names the owed Lemma-9
literature pass as binding before any mint-grade consumption of TP.

The Lemma-9 leg of L411's literature pass remains unread. The existing catalog
also records L46's Eliahou-style neighborhood as consistency-only with no source
on the proof path, and L526's corner-window door, L528's Lopez–Stoll route and
L580's lineage lead as adjacent prior art or catalog uses. None of those
statements, uses or proofs receives coverage from the counting-function
extraction. The consumer's López–Stoll fixtures are not source evidence for
this paper.
