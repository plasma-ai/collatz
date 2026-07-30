# Staged product — probe cell B (one_defect_uck_rung), iteration 33.1

Tier 0 throughout, author-recorded. No id held, nothing minted. The parent's
REVIEW files; this directory is the staged hand-off.

## Verdict: hardened-for-minting (as re-scoped to the skeleton material)

The K <= 60 probe closed clean: 32,049,847 tuples / 349,923,254
configurations at Delta > 0, ZERO integral fixed points of either sign,
ZERO battery residuals, held-out 51..60 pass (battery frozen on 2..50).
All five mandatory kill tests RUN and held (twin at (7,11) reconstructed as
the Delta < 0 hit; block identity on 4,000+6,000 fresh words; six-monomial
display re-verified against an independent transcription from the route
page on the 8,010 box + 1,700 fresh configs; bounds on every command line;
regularity held-out-tested). Three-seat verification chain: attack drivers
re-run bit-identically, independent implementation agrees fully at K <= 22,
census cardinality recounted independently over the whole range, REVIEW
audit SURVIVED.

## Contents and proposed homes

1. `size_step_regime_inequality.md` — S1 (exact sufficient condition for
   the size step) + S2 (its m-FREE form at D(C) > 0, in the cell data and
   the two circuit conductors — the "per-regime inequalities in the cell
   data" the route asks for) + S3 (the negative-conductor m-bound at
   D(C) < 0, closing the m-story from the other side). Proposed home: a new
   section on the route page (ground — parent places it). This copy is
   RESOLVE's extension and supersedes CONVERGE's draft of the same name.
2. `m_bound_negative_conductor.py` + `m_bound_k2_40.json` — S3's runnable
   exact check (RESULT SOUND, zero violations, K = 2..40 on the command
   line). Parent may fold into the route evidence dir at placement time.
3. Already FILED on this branch by this cell's REVIEW:
   `math/spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/evidence/`
   (nine exact checks, independent code, exit 0 < 1 s — the
   corner_integrality_path pattern).

## Fences the parent's grading must keep

- **The K <= 60 exclusion itself is NOT mintable**: K = (m-1)k + k' forces
  m <= K, and Hercher (J. Integer Seq. 26 (2023) Art. 23.3.5, Theorem 23,
  verified from the arXiv v3 text this iteration) excludes all m-cycles
  with m <= 91 — the bounded exclusion is published ground, both signs, via
  the hit-to-cycle bridge. The route's novelty threshold is exact: uniform
  in m with K UNBOUNDED. Any K <= 91 one-defect scan presented as a theorem
  candidate is a false-novelty defect (same genus as the Steiner-1977
  guard).
- The cover table's size_bound column is per cyclic word, not per rotation
  (certificates issued max-excess-last, transported by cyclic
  divisibility); ~2.8% of that column does not satisfy the inequality at
  its own rotation.
- "Regular cover" = zero residuals persist on unseen K; no per-K pattern
  rule is claimed or known.
- delta = A - K log2 3 is NOT the regime coordinate (survivors of the size
  step occur out to floor(delta) = 102); the conductor ratio decides the
  split. Large-cell closure must control conductors, not only the cell.
- Open remainder: residue-location inequalities (battery steps 2-5, ~1.3%
  of census mass) at cells failing S1/S2; the all-K route theorem. L328
  enters as width control only.
