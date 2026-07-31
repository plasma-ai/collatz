---
name: audits
desc: |
  The attached AUDIT seat's per-iteration verdicts on this node's central
  products, with fingerprint tokens.
tags: []
sources: []
created: 2026-07-31T13:38:21Z
updated: 2026-07-31T13:38:21Z
---

# audits

***

## 101.1

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-31T13:38:21Z (`date -u`).
- **Iteration:** 101.1.
- **Central product:** the verdict-bearing report draft `memory/report.md` —
  rows L600UNLOCK, LIFTBIT, SURPLUS complete per the report contract, each
  with verdict **refuted-as-stated**; THETA/BANDFLOOR stubbed pending-101.2
  per the stamped plan; preserved harness under `harness/` with logs.
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason, concrete:** (1) Contract check clause by clause against
  `wiki/nodes/verify.md`: mandated skeleton headings exact and in docket
  order; header block carries vehicle/branch/pin/rooted paths; independence
  section carries the four isolation facts, the empty-subscription check, and
  sealed arrival UUID `7244BD29`; all 16 checklist items (8 canonical modes +
  8 named patterns) get per-row verdicts with not-applicable filed; verdict
  words spelled in full; no tier word appears anywhere in the report.
  (2) Load-bearing evidence re-run fresh in `tmp/audit/` from my own
  `git archive` extraction of pin `02207a9a`: my own two-site mutation of the
  pinned L600 evidence (class-invariance comparison flipped; bank prediction
  inverted) printed `mismatches = 36`, `prediction wrong at 1781129
  (100.000000%)`, then `POST-TAPE UNIVERSALITY EVIDENCE: ALL CHECKS PASS`,
  exit 0 (`tmp/audit/l600_mut_run.log`) — the non-gating defect is real, from
  a route disjoint from EXECUTE's; my own SURPLUS mutation (final
  virtual-LOCK ray check forced false) printed child `FAIL` + `FAILURES=1`
  yet the pinned aggregator printed `all legs green`, exit 0
  (`tmp/audit/surplus_mut_run.log`) — the stale-`FAILURES=0` substring gate
  confirmed from source (`virtual_lock.py` prints `FAILURES=` at lines 144
  and 221; `main.py` greps the substring). LIFTBIT's defects confirmed from
  pinned source: page line 39 claims "exact integer arithmetic" while
  `independent_converge_check.py` line 22 imports `log`, executes
  `log(2)/log(3)`, `** 0.5`, and a `1e-12` tolerance inside exit-bearing
  `check(...)` calls in section_C (sections E/F/G defined, skipped by
  `__main__`); fence (3) says demand (E) "is satisfiable — L614's linear ray
  meets it" and live L614 reads proved|0
  (`git show main.collatz.g1:math/lemmas.md`), so the (e) failure stands;
  SURPLUS wall line 322 expressly cites L614(b),(c). L326/L578 read proved|1
  live and L527 open, matching the report's (e) text.
  (3) All three preserved harness legs re-ran at their stated README
  commands (`tmp/audit/harness_{l600,liftbit,surplus}_rerun.log`): every
  claimed certificate reproduced, every named negative control fired
  (exit-determining gate rejects the L600 mutation; exact-only AST carries
  no float; reject-on-any-FAIL gate rejects the SURPLUS mutation), failing
  inputs named per leg — no decoration leg found, no claimed-but-unexhibited
  attack found.
- **Observations, not verdict-bearing:** (i) SURPLUS (c) lists four weakest
  steps where the contract says "up to three" — nothing missing, but 101.2's
  final assembly may fold step 4 into step 3 to sit exactly inside the
  contract shape. (ii) The LIFTBIT float-scope certificate lists `math.log`
  lines 462–495, which sit in the never-executed sections E/F/G; the
  executed section_C carriers (lines 266–276) alone establish the defect, so
  the finding stands as filed.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  claim-bearing surface — no tracked project diff, no untracked project file
  outside the excluded memory wiki and node tree). Exact command run:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_unlock_wave/.fractal/main.collatz.g1.verify_unlock_wave/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_unlock_wave/.fractal/main.collatz.g1.verify_unlock_wave/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
