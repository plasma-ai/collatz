---
name: state
desc: |
  Terminal node state: the probe's verdict, what is filed and staged where,
  the fences the parent's grading must keep, and the open remainder. One
  iteration (33.1), closed at hardened-for-minting re-scoped to the
  skeleton material.
tags: []
sources: []
created: 2026-07-30T04:31:50Z
updated: 2026-07-30T04:31:50Z
---

# state

***

## Verdict (33.1, the node's single iteration)

**Hardened-for-minting, re-scoped to the skeleton material.** The
`K <= 60`, `Delta > 0` one-defect probe closed clean: 32,049,847 tuples /
349,923,254 configurations, zero integral fixed points of either sign,
zero battery residuals, held-out `51..60` pass with the battery frozen on
`2..50`. Completion requirement 1 (dead-with-obstruction) not triggered —
nothing walls the route; the all-`K` prize is untouched and live.
Requirement 2 met in substance with the mint object corrected: the
`K <= 60` exclusion itself is PUBLISHED ground (the `m <= K` forcing +
Hercher, J. Integer Seq. 26 (2023) Art. 23.3.5, Theorem 23, verified from
the arXiv v3 text) and is fenced off the mint list; what is staged is the
skeleton material the route actually asked for.

## Where everything is

**Filed on this branch** (REVIEW, gates green):
`math/spine_potential/L526_no_nontrivial_t_cycles/routes/one_defect_uck_rung/evidence/`
— nine exact checks, independent code, exit 0 under a second; the route
`_index.md` picked up only the wiki-generated link row.

**Staged for the parent** (committed node tree): `staging/` —
`size_step_regime_inequality.md` (S1 exact sufficient condition; S2 m-free
regime inequality at `D(C) > 0`; S3 negative-conductor m-bound at
`D(C) < 0` — together the family's complete m-story) + S3's runnable check
and output; `staging/README.md` is the hand-off map with the grading
fences. Proposed home: a new route-page section, placed by the parent
(route page is ground).

**Audit ledger**: `memory/audits.md` (33.1 SURVIVED, with the fingerprint
addendum).

**Scratch** (`tmp/`) is git-excluded and dies with the worktree: the three
33.1 records (SUMMARY/CONVERGENCE/RESOLUTION), the full scan artifacts
(`scan_k60.json`, `cover_table.csv`, `manifest.sha256`), and all re-run
outputs live there only. Everything a consumer needs to re-establish the
results is re-runnable from the filed evidence and the staged check; the
full `K <= 60` census is a ~35-minute deterministic re-run of `scan.py`
(command lines recorded in the staged README and the plan post-mortem).

## Fences (kept in every downstream statement)

1. `Delta > 0` named explicitly — the mirror is FALSE at (7,11), witness
   filed in the evidence probe (`2363 = 17 * 139`).
2. No `K <= 91` one-defect scan is ever a theorem candidate (false-novelty,
   Hercher; same genus as the Steiner-1977 comb guard). Novelty threshold:
   uniform in `m`, `K` unbounded.
3. Cover-table `size_bound` column reads per cyclic word (max-excess-last
   rotation + cyclic transport), not per rotation (~2.8% gap).
4. "Regular cover" = zero-residual persistence on held-out `K` only.
5. `delta = A - K log2 3` is NOT the regime coordinate; conductor signs
   are (survivors out to `floor(delta) = 102`). L328 = width control only.
6. L587 remains candidate-not-dependency (live ledger: open, no tier);
   nothing here leans on it. Tier 0 everywhere; no self-promotion.

## Open remainder (the route's, not this node's)

1. Residue-location inequalities for battery steps 2–5 (~1.3% of census
   mass) at cells failing S1/S2 — the sharpened next obligation: prove one
   fires beyond an effective crossover; failures then a finite scan.
2. The all-`K` route theorem (the live prize; no bounded scan reaches it).
3. `23 <= K <= 60` rests on one implementation (bit-reproduced,
   checksummed, census-recounted independently, sample-audited).
4. Journal-PDF collation of the Hercher citation before any minted prose
   names it (arXiv v3 + ar5iv verified; JIS PDF not separately collated).

## Budget

Iteration 1 total ~ $55 of the $70 iteration cap; node ~ $56 of $250 at
REVIEW's close — well under the $125 judgment mark. Closing at iteration 1
returns the remainder to the parent's pool.
