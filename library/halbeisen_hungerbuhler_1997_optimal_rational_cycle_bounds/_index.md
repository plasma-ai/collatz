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
updated: 2026-11-25T08:37:39Z
---

# Halbeisen–Hungerbühler (1997): Optimal bounds for the length of rational Collatz cycles

[[_index|..]]

[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/equation_2|equation_2]]: Equation (2): the finite binary-word counting function, its source
conventions, and the separate consumer normalization Phi_R.

[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/evidence/_index|evidence/]]: Retained source-examination material and exact inputs.

***

## Version read and locations

The PDF read has 13 pages and preserves the author-copy title *Optimal bounds
for the length of rational Collatz cycles* and the printed author names Lorenz
Halbeisen and Norbert Hungerbühler. The copy's URL and retrieval date were not
recorded. The copy read was
`halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds.pdf`
(216,615 bytes). The file is a preprint rendering that prints no notice, and no
publisher edition is held; the term is unstated. The bibliographic journal range
below is distinct from the pagination visible in this copy: the inspected pages
are numbered 1, 2 and 3. An exact correspondence to individual journal pages has
not been verified.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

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
Section 4.4, printed pages 11–12). Carded because the Christoffel inequality TP,
[[../wiki/theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411]],
is proved at reviewed tier 1 on an independent whole-statement review
and grade of 2026-10-21, with no literature comparison made, and its
roadmap names the owed Lemma-9 literature pass as binding before any
mint-grade consumption of TP.

The Lemma-9 leg of L411's literature pass remains unread. The existing catalog
also records L46's Eliahou-style neighborhood as consistency-only with no source
on the proof path, and L526's corner-window door, L528's Lopez–Stoll route and
L580's lineage lead as adjacent prior art or catalog uses. None of those
statements, uses or proofs receives coverage from the counting-function
extraction. The consumer's López–Stoll fixtures are not source evidence for
this paper.

## Merle's erratum

[[merle_2026_errata_halbeisen_hungerbuhler_lagarias/_index|Merle's
unrefereed erratum note]] (version 2, November 7, 2026) lists nine slips in
this paper, located by journal page (pages 228–238), each with a correction
backed by a Lean theorem or a script, and states that none of them
invalidates a theorem of the paper. On the statements this card records:

- Equations (2)–(4), the counting-function recursion, its explicit sum and
  the concatenation rule, carry no erratum. The note reads φ as the function
  of (2), and the formalization below lists (2), (3) and (4) as proved.
- The note says that the §4.4 example behind the abstract's bound, at least
  102 225 496 elements once the conjecture is verified up to
  m = 212 366 032 807 211, stands, and corrects three slips in its proof: the
  Second step cites Lemma 1 where the bound used is Proposition 1's; the
  Third step writes q_16 where p_16 = 17 087 915 is meant
  (q_16 = n(p_16) = 10 781 274); and the Fourth step does not show the
  inequality for lengths below p_16, which the note derives for
  160 < l < p_16 from the inequality in the proof of Theorem 3, leaving
  l ≤ 160 to a direct check.
- Lemma 9, the neighborhood that L411's owed literature pass names: the note
  finds the end of the proof of (15) brief and says that (15) holds, and the
  formalization lists (14) and (15) as proved without their superfluous
  hypotheses. The note compares Lemma 9 with no other result, so that
  literature pass stays open.
- The other items: Lemma 1 must exclude the cycle {0} from "positive or
  negative"; a strict inequality in the proof of Lemma 5 should be weak; the
  proof of Lemma 6 bounds its function only through limits as l → ∞, the
  lemma itself being true; Theorem 4's numerator has a misplaced parenthesis,
  the intended formula being Corollary 1's; the "optimal" remark before
  Theorem 4 fails literally at cycle length 3 and holds in the sense that the
  first inequality of (11) is attained; and the right shift ρ_l of §5 should
  end in s_{l−1}, not s_2. Among its further remarks, Remark 1 has no proof
  in the paper.

The author copy this card reads prints the same text at the items of
journal pages 236–238 (Theorem 4, the "optimal" remark, the four steps of
the §4.4 example and ρ_l) on its printed pages 11–12, where Lemma 9 is
stated on page 12, as read on its page images; the items of journal pages
228–234 were not compared with it. The note's corrections
were read, not checked, and the read status above is unchanged.

## Outside formalization

Eric Merle's Lean development of this paper, the `hh1997/` folder of the
repository
[one-obstruction-three-faces-lean](https://github.com/ericmerle3789/one-obstruction-three-faces-lean),
is archived with the rest of his Lean stack as release v1.9 on Zenodo
([10.5281/zenodo.24052983](https://doi.org/10.5281/zenodo.24052983),
November 8, 2026, CC BY 4.0). The folder's README and the Zenodo record,
read 2026-11-25, state that every result the paper proves, 71 frozen
statements including Remark 1's bound 1/2 for l > 10^3, is kernel-checked
with no `sorry` in the proofs, no `native_decide` and only the axioms
`propext`, `Classical.choice` and `Quot.sound`; one unused `sorry` marker
sits in a reused dependency, on which, by the recorded axiom logs, no
theorem of the folder depends. The §4.4 example is proved under the named
hypothesis that the conjecture is verified up to m, and Remark 2 and two
figures the paper quotes from other authors are not formalized. The record
states that the Lean text was written by an AI system under the author's
direction. The folder's `lean-toolchain` pins `leanprover/lean4:v4.34.0`
(read at tag v1.9). The advisory of 2026-08-02 on a Lean 4 kernel soundness
defect (https://openwall.com/lists/oss-security/2026/08/02/1) states the
affected range as all Lean 4 versions up to and including v4.31.0, with
nightlies through 2026-07-27, and the fix as nightly-2026-07-29; v4.34.0
lies outside that range. The development has not been built, replayed or
audited here: these are the author's checks, reported and not counted, and
no corpus page consumes it.
