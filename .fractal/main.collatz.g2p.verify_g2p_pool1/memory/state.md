---
name: state
desc: |
  The node's current docket position: lots filed, lots open, and the
  standing facts the next PLAN builds on.
tags: []
sources: []
created: 2026-07-29T22:26:59Z
updated: 2026-07-29T22:26:59Z
---

# state

## Docket position

- **Lot 1 (L581): filed.** Verdict on `REPORT.md` (seed root), verdict word
  spelled in full; audit ledger verdict SURVIVED with matching fingerprint.
  Harness preserved at `harness/lot1_l581/` (four legs + README with rerun
  commands and failing inputs); venv bootstrap and extraction commands are in
  the report's Harness index.
- **Lot 2 (L571): filed.** The report records the exact arithmetic clauses
  that survived and the load-bearing general-finite-\(U\) scope gap in clause
  (v): L167 requires per-form witness augmentations for window-tuned reads,
  while L571 proves off-exceptional-set survival only for its standard
  four/five-family inventory. Harness preserved at `harness/lot2_l571/`
  (incremental word lifting, direct-definition ledger census, and citation-fit
  attack, each with mutation controls).
- **Lot 3 (L564): next; then Lot 4 (L563).** Wallk pair, L564 before L563 (staging
  order); heavy census compute (depth 55 / minima to 53) — budget the
  disjoint legs accordingly.
- **Lot 5 (windowed table):** independent 18-point recomputation per the
  L568 window conventions + `doors/windowed_table_pass` spec;
  machine-readable table + generator + disjoint reproduction leg; final iteration
  also assembles the report, radios the per-lot verdict summary to the
  commissioning parent at priority 7, and fires the finish.

## Standing facts

- Report grows lot by lot on `REPORT.md`; no empty stubs for unfiled lots.
- `tmp/` (node scratch) is git-excluded and dies between iterations: the
  venv at `tmp/venv/` and artifact extractions must be re-created per the
  report's bootstrap commands; treat stale `tmp/` records accordingly.
- Isolation baseline and inbox/subscription log: `memory/isolation.md`
  (merge-base = frozen pin `f372071c...`; update each PREPARE).
- Parent branch moves while this node stays blind (it had advanced past the
  pin already); the (e) dependency read is always
  `git show "${CURRENT_BRANCH%.*}":math/lemmas.md` at filing time.
- Spend to date ≈ $28 of the $220 cap after the first lot — pacing holds
  for one lot per iteration with the table pass and close-out in the last.
