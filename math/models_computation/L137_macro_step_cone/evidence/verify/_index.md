---
name: models_computation/L137_macro_step_cone/evidence/verify
desc: |
  Verify leg for L137, preserved from the fresh-context
  adversarial verification round: the verifier's own MS-Aff encoder
  and exact simplex/Farkas checker, committed verbatim, together
  with its verifying Farkas duals for BOTH j%16 grid cells — the
  pair the committed grid decides by theorem. The wrapper
  regenerates both 212-row systems from the preserved encoder, diffs
  the pinned duals' row labels, re-checks the three dual conditions
  exactly, and runs corrupted-dual controls. Exit 0 = green.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-07-23T21:16:50Z
---

# models_computation/L137_macro_step_cone/evidence/verify

[[models_computation/L137_macro_step_cone/evidence/_index|..]]

[[models_computation/L137_macro_step_cone/evidence/verify/D_jm16.json|D_jm16.json]]: The
campaign's pinned grid-run record for the D cell at j%16: a system
of 212 rows and 144 variables, verdict UNSAT with a self-verified
exact Farkas dual (5.28 s solve on the campaign hardware),
re-checked exactly by `run.py`.

[[models_computation/L137_macro_step_cone/evidence/verify/Dp_jm16.json|Dp_jm16.json]]: The
campaign's pinned grid-run record for the D' cell at j%16: a system
of 212 rows and 144 variables, verdict UNSAT with a self-verified
exact Farkas dual (2.48 s solve on the campaign hardware),
re-checked exactly by `run.py`.

[[models_computation/L137_macro_step_cone/evidence/verify/msaff.py|msaff.py]]: The
verifier's independent MS-Aff(M, M') cone encoder, derived from the
L137 statement text alone before any author evidence code was read:
it normalizes states to (shape, i, j), parametrizes the rows as
exact cones from its own derivation, and encodes membership plus
the exactly-split residue sub-cone normal form as an
{A x >= b, x >= 0} system over Fractions.

[[models_computation/L137_macro_step_cone/evidence/verify/run.py|run.py]]: The
gate: regenerates both j%16 systems deterministically from the
frozen encoder's row tables, diffs the pinned duals' row labels and
shapes against the regenerated systems, re-checks each Farkas dual
exactly (y >= 0, yT A <= 0, yT b > 0, Fraction arithmetic) with the
frozen standalone checker, and confirms a corrupted-dual negative
control is rejected on each system.

[[models_computation/L137_macro_step_cone/evidence/verify/simplex.py|simplex.py]]: The
verifier's exact-rational Phase-I simplex (Bland's rule) with
Farkas duals, written before reading any author evidence code; its
check_farkas and check_point routines are standalone verifiers in
plain exact arithmetic, independent of the simplex itself, and are
what `run.py` gates on.

***

**Provenance.** `msaff.py` (the MS-Aff cone encoder) and
`simplex.py` (exact Fraction simplex with the standalone Farkas
checker) were written by the fresh-context verifier of the
MS-boundary band from the statement text alone and written
before any author surface was opened; both are committed here
verbatim. `D_jm16.json`
and `Dp_jm16.json`
are that campaign's grid-run records for the two j%16 cells:
212-row / 144-variable systems, UNSAT with self-verified Farkas
duals (5.3 s and 2.5 s solve time on the campaign hardware).

**What it re-establishes.** The two grid cells the committed pipeline decides by
theorem (L139 Corollary S through L138's localization; see the statement and the
[[models_computation/L137_macro_step_cone/doors/jmod16_direct_duals/_index|jmod16_direct_duals]]
door) also carry direct LP infeasibility certificates in this tree, produced and
verified by machinery independent of the author encoder: `run.py` regenerates
both systems from the preserved encoder, requires exact label/shape agreement
with the pinned records, re-checks each dual exactly (y >= 0, yT A <= 0, yT
b > 0), and confirms a corrupted dual is rejected. The by-theorem route remains
the decision of record; this route is independent corroboration making the pair
certificate-backed.

**Running it.** `python3 run.py` (~1 s; exact Fraction arithmetic
in every verdict; exit 0 = green).
