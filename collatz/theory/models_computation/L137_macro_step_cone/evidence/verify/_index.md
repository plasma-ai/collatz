---
name: theory/models_computation/L137_macro_step_cone/evidence/verify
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
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L137_macro_step_cone/evidence/verify

[[theory/models_computation/L137_macro_step_cone/evidence/_index|..]]

[[theory/models_computation/L137_macro_step_cone/evidence/verify/D_jm16.json|D_jm16.json]]: ...

[[theory/models_computation/L137_macro_step_cone/evidence/verify/Dp_jm16.json|Dp_jm16.json]]: ...

[[theory/models_computation/L137_macro_step_cone/evidence/verify/msaff.py|msaff.py]]: ...

[[theory/models_computation/L137_macro_step_cone/evidence/verify/run.py|run.py]]: ...

[[theory/models_computation/L137_macro_step_cone/evidence/verify/simplex.py|simplex.py]]: ...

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
[[research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals/_index|jmod16_direct_duals]]
door) also carry direct LP infeasibility certificates in this tree, produced and
verified by machinery independent of the author encoder: `run.py` regenerates
both systems from the preserved encoder, requires exact label/shape agreement
with the pinned records, re-checks each dual exactly (y >= 0, yT A <= 0, yT
b > 0), and confirms a corrupted dual is rejected. The by-theorem route remains
the decision of record; this route is independent corroboration making the pair
certificate-backed.

**Running it.** `python3 run.py` (~1 s; exact Fraction arithmetic
in every verdict; exit 0 = green).
