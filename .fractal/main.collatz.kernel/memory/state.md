---
name: state
desc: |
  Per-target status board for the kernel lane's Phase-1 docket --
  what is landed, staged, in flight, and untouched, with the live
  blockers named. Pruned to current truth every REVIEW, never
  appended as history.
tags: []
sources: []
created: 2026-07-31T00:06:47Z
updated: 2026-07-31T00:06:47Z
---

# state

## Phase-1 target board (as of 70.1 REVIEW)

| target | status | detail |
| --- | --- | --- |
| L582 | **kernel content LANDED tracked; triple STAGED** | `Content.lean` (whole four-clause content, plain-namespace) + `D3Bridge.lean` filed at `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/`, manifest regenerated (3297 constants / 99 modules / 25 claims, AUDIT PASS). Triple (Statement/Proof/Fidelity) in the node dir's `staged/l582/` (beside `memory/`, outside the wiki) with digests + landing procedure; blocked only on the cross-pen `lean:` pin (p6 asks in flight). Statement correspondence audited clause-by-clause by CONVERGE, spot-walked by RESOLVE, fresh-read by REVIEW: faithful, zero drift found. |
| L683 | **leaf to spawn (MANAGE 70.1)** | Dossier-first lift-or-wall charter, $200 tranche, plan 70.1 §6. Seed must carry the dependency-fence line: L683's page declares NO `depends_on`, so its eventual claim surface must close over `Collatz/Core/` + Mathlib only — any `Collatz.L<m>.*` constant (definitions included) in the closure puts an undisclosed manifest row and fails reflint. |
| L581-PI | untouched (by design) | Next PLAN prices it from 70.1 calibration. Live row tier 0; PI warrant = verify_second_cycle Lot 3, frozen `_index.md:24-32`. Its `depends_on` rows (L325, L326, L362, L584) have NO kernel surface — a conditional (hypothesis-form) fragment landing is forced, not preferred; kernel-scope disclosure required. |
| L393(a)+(b) | untouched (by design) | Same forced-conditional situation: all six `depends_on` rows kernel-absent. Statement as repaired at pin `363fde28` (page byte-unchanged since). Re-check the live row before building — g2p grading may still be in flight. |

## Live blockers

- **The `lean:` pin (Seam A):** no triple can COMMIT green until the
  target page carries `lean: Collatz.L<id>.claim`. Repair rehearsed
  green at tier 1 (one frontmatter line + `tools ledger`, one ledger
  cell). Two p6 asks to `main.collatz` in flight (PLAN 70.1;
  CONVERGE 70.1 id `C958F36D`). MANAGE relays any reply.
- **The dependency fence (Seam B):** manifest `depends` records ANY
  `Collatz.L<m>.*` constant in a claim's closure (definitions too);
  reflint gates it against the page's `depends_on`. Per-target
  consequences on the board above.

## Calibration headline

An L582-class lift (mechanical, dependency-resident) costs ≈$55
own-thread end-to-end, not the ≈$126 priced — see calibration.md.
