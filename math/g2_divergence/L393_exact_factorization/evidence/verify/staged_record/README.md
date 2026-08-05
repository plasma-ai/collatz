---
name: g2_divergence/L393_exact_factorization/evidence/verify/staged_record/README
title: L393(a)+(b) kernel content — hypothesis-form fragment, permanent plain decls
desc: |
  Staged L393(a)+(b) filing-package README (tier-0 author record): the
  three tracked module digests at filing, the fidelity auditor's
  reading list, and the disclosed safe-direction rendering choices.
  The object of the open re-audit named by the fidelity-audit docket.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-08-05T00:00:00Z
---

# L393(a)+(b) kernel content — hypothesis-form fragment, permanent plain decls

Kernel content for **clauses (a) and (b)** of L393 — the EXACT
FACTORIZATION and FAKE-DIV sentences of
`math/g2_divergence/L393_exact_factorization/_index.md` (the live row is
`math/lemmas.md`, id L393). Three plain-namespace modules at tracked
`lean/Collatz/G2Divergence/L393_ExactFactorization/`, **no claim surface
now or later**: a `Collatz.L393.*` triple would be statement drift by
construction, because the filed L393 statement includes clause (c)
(metamathematical — a provability-gap assertion, not a mathematical
statement) and clause (d) (the reduction over the L330/L343/L341/L535
cone), and this fragment renders (a)+(b) only.

There is therefore **no triple pending** here, and nothing in this
directory waits on a `lean:` pin — like the L581-PI fragment, this content
landed green on its own (no grant application consumed).

Tracked modules and their digests at filing (70.3):

- `Definitions.lean`
  `1e4fa2492ca57fccb70922f084c9e93d561febc45ae7a17eb6638e796bab3787`
  — the filed coordinates (`e_p`, `R_p = 3^p/2^{e_p}`, partial
  reciprocal mass, the L325 product `P_N`, `y_p`), the axis predicates
  (`L393Divergent`, `L393RatioDrifts`, `L393CofinallyTame`,
  `L393ReciprocalConvergent`), `l393Log2`, the inline-proved exact
  transfer identity `x_p = x_0 P_p R_p` from the filed Syracuse
  recurrence (`l393_syracuse_transfer`, with the `y_p = x_0 P_p` form),
  and the first-axis dichotomy
  `l393_ratioDrifts_iff_not_cofinallyTame`.

- `Factorization.lean`
  `6cc5d874184abb6f9610cc0b0bf649a653db5a5639ee5058bed14afeea671733`
  — clause (a): `l393_four_cell_classification` (exhaustiveness),
  `l393_cells_pairwise_disjoint` (disjointness — together the filed
  word "classify"), `l393_exact_factorization[_syracuse]`
  (`FLOOR ↔ kill(DIV) ∧ kill(FD)`, **no fake-DIV premise in the type**
  — the repaired attribution syntactically enforced), and clause (b)'s
  sole logical use, `l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV`.

- `FakeDiv.lean`
  `91113b98802a056b2efed50c12c9c1e4b7add4c580e551449366f03bdd68981b`
  — clause (b), both filed sentences: `l393_fakeDIV_empty[_syracuse]`
  (the fake-DIV cell is empty; **one direction only** — no declaration
  concludes tameness from summability),
  `l393_killDIV_iff_wholeTameSideEmpty[_syracuse]` (clause (b)'s
  identification of kill(DIV) with emptiness of the whole
  cofinally-tame side), and `l393_quantified_dip_cost[_syracuse]` (the
  dip cost with the literal constant `3 * Real.log 2` and the filed
  `(d − W − log₂ x₀)` form), with the L325(c) lower constant
  `3 log P ≤ Σ 1/x` proved inline.

## What the fidelity auditor reads

1. `l393_ab_correspondence.md` (here) — the sentence-by-sentence map
   from the filed row to the Lean declarations: coordinate dictionary,
   hypothesis directions, the repaired clause-(b) attribution, the
   exact dip constant, and the exclusion of clauses (c)+(d). Note: its
   closing section cites `axioms_03.log`, an ATTACK-scratch artifact
   name from the authoring run; the durable evidence is the tracked
   build itself (below), reproduced three times in purged clones before
   filing and once more by the REVIEW probe.
2. The tracked modules above, beside `lean/Manifest.json`'s three
   module rows (no claim rows).
3. The known rendering choices, all disclosed in the note and audited
   as safe-direction: hypothesis-form over ι-indexed coordinate
   packages (actual positive T-orbits instantiate through the filed
   L325 interface as prose — Seam B forbids importing a kernel-absent
   L325 surface); `L393Divergent` = odd points → ∞, licensed by the
   tier-1 L325(a) equivalence; `L393CofinallyTame` as the cofinal
   dyadic-bound form, bridged to the filed `liminf R_p < ∞` by the
   proved dichotomy; natural `W, d` per the filed nonnegative
   dyadic-scale convention; the recurrence hypothesis takes arbitrary
   `v : ℕ → ℕ` (weaker than the filed valuation — safe direction).

## Evidence

- Tracked gates at filing: `lake build` 8767 jobs green;
  `lake exe audit --emit` + `--check` → `3804 constants in 112 modules,
  27 claims: AUDIT PASS`; manifest delta exactly +3 modules, +0 claims.
- All 17 load-bearing declarations depend on exactly
  `[propext, Classical.choice, Quot.sound]` (16 probed by the attack
  driver, reproduced in three independent purged clones with
  byte-identical `RESULT.txt`; the disjointness theorem probed
  separately; five re-probed by REVIEW's own hand-transcription probe,
  which also elaborated the filed sentences against the staged types).
- Zero `sorry`, custom axioms, `native_decide`, claim-surface names, or
  cross-claim imports (import allowlist: Mathlib + the fragment's own
  modules).

Tier language: **kernel content landed** — never a tier, never a
triple. The L393 row stays tier 0 until the tree warrants otherwise.
