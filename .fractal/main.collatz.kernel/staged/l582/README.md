---
name: staged/l582/README
title: L582 triple — LANDED (pin grant 51FAA0B7 applied at 70.2 REVIEW)
desc: ...
tags: []
sources: []
created: 2026-07-31T00:06:47Z
updated: 2026-07-31T00:06:47Z
---

# L582 triple — LANDED (pin grant 51FAA0B7 applied at 70.2 REVIEW)

**LANDED at 70.2 REVIEW.** The root's grant (radio `51FAA0B7`) arrived
mid-iteration; the three surface files below were copied byte-exact into
`lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/`, the
`lean: Collatz.L582.claim` pin applied to the page (tier cell untouched),
`tools ledger` regenerated, and the gates ran green: 3117 jobs, `audited
3539 constants in 105 modules, 26 claims: AUDIT PASS` twice; manifest
L582 row exactly as rehearsed (statement sha `94df5eb0…`, `depends:
["L260"]`, trio axioms). The copies below remain as the byte-exact
staging record; the fidelity auditor reads `l582_correspondence.md` +
the tracked `Fidelity.lean`. Everything below this note is the original
staging text.

Scratch-verified (three independent gate chains: ATTACK, CONVERGE,
RESOLVE, each from purged byte-proven clones) surface files for the
L582 kernel triple. `Content.lean` is already tracked at
`lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/`
(digest `d87287034c0ce3480596c34321e02eda3156f42bdb2f90d78db4141c1a0dcd1e`);
these three complete the rigid triple:

- `Statement.lean`
  `402aae96d4bb2cf790c46f3123c9afab2d6b8f4f4c6867c08daa77c4d602ccd9`
- `Proof.lean`
  `a08052788b9bc810be503c600935d5aba1963ad2bff19fbaf0759a44a84ba1b8`
- `Fidelity.lean`
  `c3a3163acd970cd1f73b9d1a3a30945d965bf04833ff2ac5f40f1434aa5ec27c`
- `l582_correspondence.md` — the per-clause statement-correspondence
  note the fidelity auditor reads (ATTACK-authored, CONVERGE/RESOLVE
  verified; its one scope gap is the landing seam, recorded in
  conventions.md).

## Landing procedure — EXECUTED (retained for audit provenance)

The authoring-time precondition was that the L582 page carry
`lean: Collatz.L582.claim`; the root's grant satisfied it at 70.2 REVIEW.

1. Copy the three `.lean` files into
   `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/`;
   verify digests above.
2. `cd lean && lake exe cache get && lake build && lake exe audit
   --emit && lake exe audit --check`. The authoring-time measurement was
   26 claims; the surviving invariant is a one-claim delta and an L582 row with
   declarations `statement`+`claim`,
   `depends: ["L260"]`, trio axioms, statement sha
   `94df5eb05b330d3a137b3b1b03d31ef95a94dbdf48bd693f05a0819ac38bdf2b`.
3. `bash <node_dir>/scripts/test.sh` — the whole battery, reflint
   included, must be green (the pin makes the reflint join pass;
   rehearsed green at tier 1 in CONVERGE 70.1 Finding 2,
   `tmp/converge/seam_experiment.log`).
4. Report "kernel triple landed" (never "tier 2") + point the root's
   fidelity auditor at `l582_correspondence.md` and
   `Fidelity.lean`.

D3Bridge.lean is already tracked beside Content.lean — it must NEVER
be imported by `Statement.lean`/`Proof.lean` (it references
`Collatz.L527.*` vocabulary; importing it into the triple would put
an undisclosed `L527` row in the manifest `depends` and fail
reflint against the page's `depends_on: [L260]`).
