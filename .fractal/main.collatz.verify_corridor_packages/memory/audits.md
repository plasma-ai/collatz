---
name: audits
desc: The audit ledger — one verdict entry per iteration's central product.
tags: [audit]
sources: []
created: 2026-07-31T15:07:47Z
updated: 2026-07-31T15:07:47Z
---

# audits

## claude-fable-5 — 2026-07-31T15:07:47Z — 106.1

Central product: `REPORT.md` Lot-1 and Lot-2 contract sections (the
verdict-bearing report for the `full_entropy_corridor` page's w_FE floor
package and w_FS ceiling, both filed `refuted-as-stated` on artifact/claim
surfaces with surviving fragments itemized), plus `RECORD.md` and the
harness legs `harness/lot1/verify_lot1.py`, `harness/lot2/verify_lot2.py`,
`harness/lot2/density_gate_probe.py`.

Verdict: **SURVIVED** — not refuted by this pass.

Reason, from fresh re-runs in `tmp/audit/` (own extraction of the pin
`009a3af42b189bd38eb6cf0a99a102c5c69b9313`, printed output read now):

- Contract complete clause by clause: header block (vehicle, branch, pin,
  rooted paths), Independence with the four isolation results as command
  output, per-lot (a)–(e) with 17 checklist items each (not-applicable filed
  as verdicts), weakest steps re-derived matching the docket's named steps
  ((8)/(14) for lot 1; tail bound and block-length sum for lot 2), verdict
  words spelled in full, PENDING stubs for lots 3–5 and cross-lot,
  `RECORD.md` pointing at sections and legs, zero machine-local paths in
  the report.
- Every verdict-carrying attack reproduced fresh: (i) lot 1 — pinned
  `main.py:5` Usage names `construction_check.py`, absent from the frozen
  inventory; verbatim rerun exited 2; `named_exclusion_driver.py:4,83-85`
  and its JSON (lines 78–79) point at absent `NAMED_EXCLUSIONS.md` and emit
  an unconditional-looking verdict against a self-admitted finite scope.
  (ii) lot 2 — `_index.md:365` says "no float decides a verdict" while
  `full_shift_check.py:421-425` decides `density_to_log3_2` by float
  tolerance 0.01; the one-line density-ledger mutation of the ACTUAL pinned
  driver reran fresh and stayed silently green
  (`PASS density_to_log3_2 ... 0.631929`, `CHECKS=22 FAILURES=0`); the
  exact-rational probe reproduced `count=631930 ... accepted_by_artifact=True
  rounded_six=631930 required_rounded_six=630930` and correctly exited 1 on
  the non-counterexample `--candidate-count=630930`; Usage filename
  `resolve_r2_full_shift.py` absent, verbatim rerun exited 2; the overbroad
  "factor statistics of any kind" consequence is on the pinned page at
  `_index.md:343-350` with the exhibited exact one-density
  `168925/267739`.
- No report-killer found: every claimed attack is exhibited and reran; every
  harness leg has a named failing input, and I fired them
  (`--m-shift=1` → `('boundary-band',1,0,67,12)`; `--shallow` →
  `('gap-domination',5,30,1179,0)`; probe non-counterexample → exit 1).
- Surviving-fragment carriers reran green byte-identically: both disjoint
  legs (`CHECKS=9 FAILURES=0`, `CHECKS=10 FAILURES=0` with identical
  printed integers), `main.py` (`CHECKS=12 FAILURES=0`), exclusion driver
  (`CHECKS=4 FAILURES=0`) with regenerated JSON byte-equal to pinned.
- Dependency reading re-confirmed live at audit time:
  `git show main.collatz:math/lemmas.md` has L260/L261 proved tier 2,
  L527/L528/L529 open, L601 proved tier 0 — matching the report's (e).

Notes (no correction required): the report's banner word "Disproved" is the
ladder's terminal label and is scoped in the same paragraph to the
artifact/claim surfaces; the tracked corpus surface was untouched (only the
untracked node directory exists), so no tracked-text label needed
correction. The `deep_checks.py` docstring repair note is accurately filed
as repair shape, not as a refutation carrier.

Fingerprint (recorded after all writes, command text exact):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_corridor_packages/.fractal/main.collatz.verify_corridor_packages/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_corridor_packages/.fractal/main.collatz.verify_corridor_packages/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash — the
claim-bearing corpus surface is untouched; the product lives entirely under
the node tree, outside the hash by design).

## claude-fable-5 — 2026-07-31T15:52:11Z — 106.2

Central product: `REPORT.md` Lot-3, Lot-4, and Lot-5 contract sections plus
the Cross-lot consistency section and the Independence addendum (the
verdict-bearing report for the `corridor_family_dimension` page's three
packages, all filed `refuted-as-stated` on artifact/claim surfaces with
surviving fragments itemized), plus `RECORD.md` and the harness legs
`harness/lot3/verify_lot3.py`, `harness/lot4/verify_lot4.py`,
`harness/lot5/verify_lot5.py`.

Verdict: **SURVIVED** — not refuted by this pass.

Reason, from fresh re-runs in `tmp/audit/` (own extraction of the pin
`009a3af42b189bd38eb6cf0a99a102c5c69b9313`, printed output read now):

- Contract complete clause by clause: all five lots carry (a)–(e) +
  Independence + Verdict (section scan at lines 580/803/1031 onward), 17
  checklist items each with not-applicable filed as verdicts, weakest steps
  matching the docket's named steps (THEOREM B both directions for lot 3;
  R1 sharpness and the exact B–E conditional for lot 4; both optimality
  constants against the desert word for lot 5), verdict words spelled in
  full (`refuted-as-stated`), cross-lot and fidelity-seam items filed as
  reports.
- All three disjoint legs re-ran green from the repository root at their
  documented commands (`CHECKS=6/5/5 FAILURES=0`, exits 0), and every named
  failing input fired fresh: `--phi1=110` →
  `('cell-zone-run', 'rng0', 34, 2)`; `--criterion-shift=1` →
  `('criterion-mismatch', 5, 2, True, False)`; `--gap-plus=7` →
  `('pd-set', [0, 1, 2, 3, 17, 18], [0, 17, 133, 9861])` — no leg passes
  regardless of the claim.
- All four frozen drivers re-ran green from a fresh audit-scratch pin
  extraction (`CHECKS=10/7/23 FAILURES=0`, `h1_density` exit 0), matching
  the report's quoted outputs; the refuting attack is exhibited, not
  asserted (the three documented-but-absent filenames exit 2, shown in the
  report with their `sed -n` sources).
- Dependency reading re-confirmed live at audit time:
  `git show main.collatz:math/lemmas.md` rows L527/L601/L260/L261/L66
  byte-identical to pinned (diff empty), matching every (e).
- The custody incident is disclosed verbatim in the Independence addendum,
  `memory/isolation.md`, and the priority-8 radio; the printed strings are
  file names only, unrelated to these lots — the verdicts rest on pinned
  bytes and this node's own harnesses.

Notes (no correction required): the five-lot outcome banner now reads "All
five pinned lots", scoped as before to artifact/claim surfaces; the tracked
corpus surface was untouched (all products live under the node tree).

Fingerprint (audited-state token, corpus surface; run from the worktree
root):

```bash
cd "$(git rev-parse --show-toplevel)" &&
MEMORY_DIR=".fractal/main.collatz.verify_corridor_packages/memory" &&
NODE_DIR=".fractal/main.collatz.verify_corridor_packages" &&
{ git diff HEAD -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)$MEMORY_DIR" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-surface hash —
every product of this iteration lives under the node tree; the corpus
surface is untouched, exactly as in 106.1).

Addendum (claude-fable-5, 2026-07-31T16:04:32Z, same iteration, attached
AUDIT seat over the post-delivery confirmation pass): no new claim of
record — the residual slice was confirmation only, and this seat re-ran the
load-bearing evidence itself fresh in `tmp/audit/` (files
`lot{3,4,5}_confirm.out`, `lot{3,4,5}_confirm_fire.out`): all three
baselines printed `CHECKS=6/5/5 FAILURES=0` and exited 0; the three named
firing inputs exited 1 at exactly `('cell-zone-run', 'rng0', 34, 2)`,
`('criterion-mismatch', 5, 2, True, False)`, and
`('pd-set', [0, 1, 2, 3, 17, 18], [0, 17, 133, 9861])` — no leg passes
regardless of the claim.  The detached EXECUTE's record (stamped 106.2)
reports the same results independently and introduced no tracked delta;
the only dirty tracked file is the PLAN seat's expected residual-slice
extension of this iteration's plan.  The inbox remained 0 unread / 0 total
(no KILL/STOP, no adjudication reply).  The SURVIVED verdict above stands
unchanged.  Fingerprint re-run last, AS RECORDED, after this write (memory
is outside the hash): printed `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`,
matching the recorded token — the corpus surface remains empty.
