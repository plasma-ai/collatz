---
name: theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits
desc: |
  On published statements, no positive cycle of the shortcut map has 92
  to 98 circuits, and so none has at most 98. Unconditionally: the lemma
  on two consecutive odd runs at eleven cutoffs up to 2^12832, proved
  by an exhaustive finite test, and a ceiling K < 5.55 * 10^19 on the
  odd elements of a cycle with 92 to 98 circuits whose least element is
  below 2^104. The published record is 91 circuits.
tags: []
sources: []
id: L13510
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. A maximal odd run of a T-orbit is a
  maximal block of consecutive odd terms, and a circuit is such a run
  together with the even terms that follow it.
  (a) For each h among 104, 179, 298, 487, 786, 1260, 2012, 3204, 5093,
  8087, 12832 and every odd positive integer z with z + 1 <= 2^h, the
  maximal odd run beginning at z and the next maximal odd run of the
  orbit of z have at most h + 24 odd terms together.
  (b) For every m with 92 <= m <= 98, a positive T-cycle with exactly m
  circuits in one least period whose least element x_min has
  x_min + 1 <= 2^104 has fewer than 5.55 * 10^19 odd elements.
  (c) Conditional on two published statements, consumed as printed:
  (P1) the least element of a nontrivial cycle with m circuits satisfies
  x_min < 5.1825 * 10^7 m^2 (log2 3)^m when 91 <= m <= 515619 (Simons
  and de Weger, Theorem 3, version 1.44); (P2) a nontrivial cycle with
  at most 98 circuits has at least 7.76 * 10^19 odd elements (Hercher,
  Corollary 24, Table 1, first row, arXiv version 3). Then no positive
  T-cycle has exactly m circuits, for every m with 92 <= m <= 98.
  (d) Conditional on (P1), (P2) and (P3), that no nontrivial cycle has
  at most 91 circuits (Hercher, Theorem 23): no nontrivial positive
  T-cycle has at most 98 circuits. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-11-30T19:34:02Z
updated: 2026-12-05T07:13:33Z
---

# theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_proof|_proof]]: Proof that, on published statements, no positive cycle of the
shortcut map has 92 to 98 circuits, and none has at most 98: four
elementary facts, the lemma on two consecutive runs proved by an
exhaustive finite test at eleven cutoffs, one chain of cutoffs that
gives a ceiling on the odd elements for each circuit count, and the
comparison with a published floor.

[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/evidence/_index|evidence/]]: Exact checks for the exclusion of cycles with 92 to 98 circuits: the
exhaustive test that proves the lemma on two runs at eleven cutoffs
up to 2^12832, the same test against direct iteration at a small
cutoff, the chain of cutoffs and the ceiling for each circuit count,
the printed bounds, and a control with one use of the lemma fewer.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **maximal odd run** of a T-orbit is
a maximal block of consecutive odd terms, and a **circuit** is such a
run with the even terms after it. The circuits of a cycle are counted
over one least period; their starts are the local minima of the cycle.

**Three published statements**, taken as printed:

- **(P1)** the least element of a nontrivial cycle with m circuits
  satisfies `x_min < 5.1825 * 10^7 m^2 (log2 3)^m` when
  `91 <= m <= 515619`;
- **(P2)** a nontrivial cycle with at most 98 circuits has at least
  `7.76 * 10^19` odd elements;
- **(P3)** no nontrivial cycle has at most 91 circuits.

**Claim.**

- **(a), two runs.** For each h among 104, 179, 298, 487, 786, 1260,
  2012, 3204, 5093, 8087, 12832 and every odd positive integer z with
  `z + 1 <= 2^h`, the maximal odd run beginning at z and the next one
  have at most `h + 24` odd terms together.
- **(b), the ceilings.** For `92 <= m <= 98`, a positive cycle with
  exactly m circuits whose least element has `x_min + 1 <= 2^104` has
  fewer than `5.55 * 10^19` odd elements.
- **(c), 92 to 98 circuits.** If (P1) and (P2) hold, no positive cycle
  has exactly m circuits, for `92 <= m <= 98`.
- **(d), at most 98 circuits.** If (P1), (P2) and (P3) hold, no
  nontrivial positive cycle has at most 98 circuits.

(P1) is in
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Theorem 3 of Simons and de Weger]],
version 1.44. (P2) is the first row of Table 1 in Corollary 24, and
(P3) is Theorem 23, of
[[../library/hercher_2023_no_mcycles_91/_index|Hercher]], arXiv
version 3.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The [proof page](_proof.md) has the
argument. It uses no other claim of the corpus.

- **Clauses (a) and (b) are unconditional.** Clause (a) is proved by an
  exhaustive finite test, which the
  [evidence program](evidence/main.py) reruns: the test is the proof.
  Its full run takes about a quarter of an hour. Clause (b) follows
  from (a) and elementary bounds.
- **Clauses (c) and (d) are conditional on the published statements as
  printed.** The corpus has read them in the texts it holds and has not
  verified their proofs. (P2) and (P3) rest on computations that their
  paper reports. The library's card records that the journal's version
  of record of that paper differs from the arXiv text in the
  intermediate rows of Table 1; that version is not held, and its
  first row and its Theorem 23, read on the page images of its pages
  16 and 15, are the same as the arXiv text's. If a statement fails as
  printed, the clauses that use it say nothing, and clauses (a) and (b)
  stand.

## What it says

The published record excludes cycles with at most 91 circuits.
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136 (tier 0) shows that derivations from the published inputs alone cannot exclude any m from 92 on]].
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 (tier 0) excludes 92 circuits with one input from outside that family]]:
a ceiling on the number of odd elements that comes from a lemma on two
consecutive runs, used five times. This claim uses the same lemma up to
eleven times and excludes 92 to 98 circuits, the whole first row of
the table in (P2).

Each use of the lemma bounds two circuits together by their starting
bit height plus 24, where one circuit at a time allows a factor
`log2 3` for each. So each use lowers the ceiling by about that factor,
and one more use pays for one more circuit. The lemma at a cutoff h is
a finite statement with about `1.5 h^2` cases, and the cutoffs grow by
the factor `log2 3`, so each further circuit costs about four times
the work of the one before.

## What must not be concluded

- **Not an unconditional theorem.** Clauses (c) and (d) are as good as
  the published statements they name.
- **Not 99 circuits.** The first row of the table in (P2) ends at 98.
  The next row has the floor `2.74 * 10^19` up to 117 circuits. Against
  it, 99 circuits need three more cutoffs, the last near 51,700 bits.
  This claim does not include them.
- **Not a method for every m.** The work grows by a factor of about
  four with each circuit, and the published floor falls as m grows.
  An explicit bound on two runs at every height would remove the
  finite tests.
  [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1) has such a bound for any number of runs, with a constant that is not effective]].
- **Not the excess 24 at every cutoff.** *Reported data, computed and
  not rerun: the program is not in the repository.* The least excess
  for which the lemma on two runs holds at a cutoff h was found to be
  5, 9, 9, 11, 11, 14 and 12 at h = 500, 700, 1000, 1400, 2000, 2800
  and 4000, within 3 of `log2 h` from 700 on. If that growth goes on,
  the excess 24 of clause (a) fails at some cutoff between `2^18` and
  `2^24` bits, which the report gives as the range that 105 to 112
  circuits need, and a longer chain needs an excess of about
  `log2 h + 16`. This is an extrapolation from seven values and was
  not tested.
- **Not a first.** Unrefereed claims to these rungs and beyond exist:
  [[problems/collatz/no_nontrivial_cycles/_index|the problem page lists them]].
  This is an independent certificate, with every step on file.

## How to verify

Read the [proof page](_proof.md), which is short, and rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/evidence/main.py

The full run is the proof of clause (a) and checks every number of
clauses (b) to (d) in exact arithmetic. `--quick` runs the lemma at the
first seven cutoffs only, which is what 92, 93 and 94 circuits need.
Then read (P1), (P2) and (P3) in the two sources.

## Roadmap

No gap is known in clauses (a) and (b). The claim stands at tier 0
until an independent review is filed. A review should rerun the test
of clause (a) with a program of its own and read the published
statements in print, the version of record of Hercher's paper
included.

Two extensions are open. A faster test, or more computing, would carry
the chain past 98 against the next row of the table. An explicit
constant in clause (i) of L13499 at two runs would replace the finite
tests by a theorem.
