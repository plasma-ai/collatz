---
name: theory/g0_cycles/L13509_no_cycle_with_92_circuits
desc: |
  On two published statements, no positive cycle of the shortcut map
  has exactly 92 circuits. Unconditionally: a lemma on two consecutive
  odd runs, proved by an exhaustive finite test, and from it a ceiling
  K < 5.29 * 10^19 on the odd elements of a 92-circuit cycle whose
  least element is below 2^100. The published record is 91 circuits.
tags: []
sources: []
id: L13509
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. A maximal odd run of a T-orbit is a
  maximal block of consecutive odd terms, and a circuit is such a run
  together with the even terms that follow it.
  (a) For each pair (h, b) among (100, 124), (173, 197), (289, 313),
  (473, 497), (764, 788) and every odd positive integer z with
  z + 1 <= 2^h, the maximal odd run beginning at z and the next maximal
  odd run of the orbit of z have at most b odd terms together.
  (b) A positive T-cycle with exactly 92 circuits in one least period
  whose least element x_min has x_min + 1 <= 2^100 has fewer than
  52890793184393570555 odd elements.
  (c) Conditional on two published statements, consumed as printed:
  (P1) the least element of a nontrivial cycle with m circuits satisfies
  x_min < 5.1825 * 10^7 m^2 (log2 3)^m when 91 <= m <= 515619 (Simons
  and de Weger, Theorem 3, version 1.44); (P2) a nontrivial cycle with
  at most 98 circuits has at least 7.76 * 10^19 odd elements (Hercher,
  Corollary 24, Table 1, first row, arXiv version 3). Then no positive
  T-cycle has exactly 92 circuits. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-11-30T18:57:34Z
updated: 2026-12-05T07:13:33Z
---

# theory/g0_cycles/L13509_no_cycle_with_92_circuits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_proof|_proof]]: Proof that, on two published statements, no positive cycle of the
shortcut map has exactly 92 circuits: four elementary facts, a lemma
on two consecutive runs proved by an exhaustive finite test, a ceiling
on the number of odd elements from five uses of the lemma, and the
comparison with a published floor.

[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/evidence/_index|evidence/]]: Exact checks for the exclusion of cycles with 92 circuits: the
exhaustive test that proves the lemma on two runs at its five
cutoffs, the same test against direct iteration at a small cutoff,
the chain of cutoffs and the ceiling on the odd elements, and the two
printed bounds at m = 92.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **maximal odd run** of a T-orbit is
a maximal block of consecutive odd terms, and a **circuit** is such a
run with the even terms after it. The circuits of a cycle are counted
over one least period; their starts are the local minima of the cycle.

- **(a), two runs.** For each pair `(h, b)` among `(100, 124)`,
  `(173, 197)`, `(289, 313)`, `(473, 497)`, `(764, 788)` and every odd
  positive integer z with `z + 1 <= 2^h`, the maximal odd run beginning
  at z and the next one have at most b odd terms together.
- **(b), a ceiling.** A positive cycle with exactly 92 circuits whose
  least element has `x_min + 1 <= 2^100` has fewer than
  `52890793184393570555` odd elements. That number is below
  `5.29 * 10^19`.
- **(c), the exclusion, on two published statements.** Suppose
  - **(P1)** the least element of a nontrivial cycle with m circuits
    satisfies `x_min < 5.1825 * 10^7 m^2 (log2 3)^m` when
    `91 <= m <= 515619`;
  - **(P2)** a nontrivial cycle with at most 98 circuits has at least
    `7.76 * 10^19` odd elements.

  Then no positive cycle has exactly 92 circuits.

(P1) is in
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Theorem 3 of Simons and de Weger]],
version 1.44. (P2) is the first row of Table 1 in
[[../library/hercher_2023_no_mcycles_91/_index|Corollary 24 of Hercher]],
arXiv version 3.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The [proof page](_proof.md) has the
argument. It uses no other claim of the corpus.

- **Clauses (a) and (b) are unconditional.** Clause (a) is proved by an
  exhaustive finite test, which the
  [evidence program](evidence/main.py) reruns in about a second: the
  test is the proof. Clause (b) follows from five uses of (a) and
  elementary bounds.
- **Clause (c) is conditional on (P1) and (P2) as printed.** The corpus
  has read both statements in the texts it holds and has not verified
  their proofs. (P2) rests on a computation that its paper reports.
  The library's card records that the journal's version of record of
  that paper differs from the arXiv text in the intermediate rows of
  Table 1; that version is not held, and its first row, read on the
  page image of its page 16, is the same as the arXiv text's.
  If either statement fails as printed, clause (c) says nothing, and
  clauses (a) and (b) stand.

## What it says

The published record excludes cycles with at most 91 circuits:
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23]].
The published inputs alone do not reach 92:
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136 (tier 0) shows that derivations from them cannot exclude any m from 92 on]].
Clause (c) reaches 92 with one input from outside that family, the
ceiling of clause (b). The published ceiling at `m = 92` is above
`3.4 * 10^20` and does not contradict (P2). The ceiling here is below
`5.29 * 10^19` and does. It is also below L136's witness
`K = 77692117359936589403`, so there is no conflict with that no-go.

The ceiling comes from the first ten circuits. (P1) puts the least
element of a 92-circuit cycle below `2^100`. Clause (a) then bounds
the odd elements of circuits 0 and 1 together by 124, where the bound
from one circuit at a time would be about 258. Four more uses of (a)
carry this through ten circuits, and from there the bit height at most
multiplies by `log2 3` at each circuit.

## What must not be concluded

- **Not an unconditional theorem.** Clause (c) is as good as (P1) and
  (P2).
- **Not 93 circuits, as it stands.** The chain here uses clause (a)
  five times and stops at ten circuits. At `m = 93` it gives a ceiling
  above `8.3 * 10^19`, which is more than the floor of (P2). Each
  further use of the lemma, at a cutoff about `log2 3` times larger,
  lowers the ceiling by about that factor, so a longer chain can reach
  further. This claim does not include one; L13510 does.
- **Not a method for every m.** Each use of the lemma needs an
  exhaustive test whose size grows like the square of its cutoff, and
  the cutoff grows by the factor `log2 3` at each use. The floor of
  (P2) holds up to 98 circuits and is lower beyond.
- **Not a first.** Unrefereed claims to this rung and beyond exist:
  [[problems/collatz/no_nontrivial_cycles/_index|the problem page lists them]].
  This is an independent certificate of the rung, with every step on
  file.

**Relation to the corpus.**
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0) bounds K by m for every cycle, with a bound that is far weaker at m = 92]];
this claim uses none of it.
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1) shows that only finitely many cycles have fewer than c ln K circuits]],
by a route with no explicit constant.

## How to verify

Read the [proof page](_proof.md), which is short, and rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13509_no_cycle_with_92_circuits/evidence/main.py

The run is the proof of clause (a) and checks every number of clauses
(b) and (c) in exact arithmetic. Then read (P1) and (P2) in the two
sources.

## Roadmap

No gap is known in clauses (a) and (b). The claim stands at tier 0
until an independent review is filed. A review should rerun the test
of clause (a) with a program of its own and read (P1) and (P2) in
print, the version of record of (P2) included.

The chain can be made longer, with one more use of the lemma for each
further circuit, at cutoffs that grow by the factor `log2 3`.
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0) does this, with one chain of eleven cutoffs, and excludes 92 to 98 circuits on the same two published statements]].
