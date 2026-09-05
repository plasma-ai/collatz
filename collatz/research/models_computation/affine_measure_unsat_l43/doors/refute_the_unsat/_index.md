---
name: research/models_computation/affine_measure_unsat_l43/doors/refute_the_unsat
desc: |
  Walled door: the adversarial program against the UNSAT verdicts —
  existence attack (any exact SAT witness refutes outright),
  independent re-encoding with own Farkas duals, core minimality
  points, the D' core re-derived from scratch — plus the
  demotion-grade label-translation catch: the core as first printed
  (T1/T7 at i even) is jointly SAT, kept falsifiable by an exact
  witness leg. Walled by the verified duals and the hand-checkable
  core chain.
tags: []
sources: []
status: walled
created: 2026-07-23T18:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/affine_measure_unsat_l43/doors/refute_the_unsat

[[research/models_computation/affine_measure_unsat_l43/doors/_index|..]]

***

**Walled** (by [_proof](../../../../../theory/models_computation/L43_affine_measure_unsat/_proof.md): every UNSAT verdict
carries an independently verified Farkas dual, and the core's
infeasibility is certified by a pencil-arithmetic chain that uses
no solver at all).

**The attack design.** Refute the claim by independent
re-derivation, relying on nothing from the claim's own code. (i) The
existence attack: re-encode both classes from the statement alone
and search for a SAT point — any exact feasible measure refutes the
claim outright, and the encoding is small enough that a solver
verdict is immediate; verify any candidate point row by row in
exact arithmetic before crying refutation. (ii) Re-derive Farkas
duals for every UNSAT with an independent implementation and check
the three dual conditions (y >= 0, y^T A <= 0, y^T b > 0) against
the re-supplied primal. (iii) Attack the core: check the seven
constraints are really constraints of the system (label translation
included — see the catch below), that they are jointly UNSAT, and
that each single deletion turns them SAT with a verifiable witness
point; a wrong core fails one of the three. (iv) Attack the D' gate:
re-derive the mirror table from L42's inventories, re-run the
decision, and re-extract the plain core — the claim pins it to
{T2' corner, T5' corner}, a two-point target that either reproduces
or does not.

**The label-translation catch.** The decision procedure names
sub-rows by cone-variable parity while the statement speaks a-count
parity, and the two differ by the rows' offsets (T1 has i = u + 3
and T7 has i = u + 1, so u even means i ODD there, while T6 has
i = u). The core as FIRST printed translated the T1/T7 labels as "i
even" — and that set of seven constraints is jointly SATISFIABLE,
so the printed core was refutable as stated: a demotion-grade
defect, caught by detached audit before any pointer went out and
repaired to the corrected core of the statement. The claim's
evidence keeps the catch permanently falsifiable: it produces an
exact SAT witness for the mistranslated set and verifies the
corrected set UNSAT side by side. Sub-rows on this page's pages are
labelled by a-count parity directly, so the translation step that
caused the slip no longer exists in the committed encoding.

**Why it is walled.** Every prong of the program is absorbed as a
permanent evidence leg: table-vs-simulator validation, both
decisions with verified duals, the core with per-constraint
minimality witness points, the mistranslated-core SAT witness, the
D' gate with its pinned two-constraint core and minimality, plus
mutation probes (a corrupted dual coordinate fails verification; a
parity-stable T6 mutant fails table validation). The core chain in
_proof.md certifies the central infeasibility with no machine in the
loop. Reopening requires a genuinely new failure mode — an error in
the encoding equivalence itself (the one prose step, stated in
_proof.md for exactly this purpose) — not a re-run.
