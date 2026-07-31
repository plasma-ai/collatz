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

## 101.2

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-31T14:34:50Z (`date -u`).
- **Iteration:** 101.2.
- **Central product:** the completed verdict-bearing report
  `memory/report.md` (byte-identical keeper `REPORT.md`, SHA-256
  `7e58bfe4…` both) — all five docket rows plus spare L610 filed per the
  report contract, every verdict **refuted-as-stated**; preserved harness
  legs `harness/theta/attack.py` and `harness/bandfloor/attack.py` with
  logs; four radios sent (`57276B1F` prio 8 root-trigger THETA, `93E710F3`
  and `C3C0DD0D` prio 10 artifact findings, `44C93431` prio 7 report-ready
  with all five verdicts and the ROOT-TRIGGER flag in the subject).
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason, concrete:** (1) Contract check clause by clause: the 39-heading
  skeleton is exact and in docket order with spare L610 by its own id; all
  16 checklist items per reached row with not-applicable filed; weakest
  steps ≤ 3 per row (SURPLUS's fourth step folded into step 3 — the only
  change to rows 1–3 besides header/independence updates, confirmed from
  `git diff`); verdict words spelled in full; no tier word anywhere
  (grep empty); header carries vehicle/branch/pin/rooted paths including
  the absent-path disclosures; independence carries the four isolation
  facts, the empty-subscription check, and sealed arrival UUID `7244BD29`.
  (2) Load-bearing facts re-verified from my own reads of committed bytes:
  my own `git cat-file -e` at pin `02207a9a` confirms
  `leads/band_return_seed_floors` and
  `g1_tower/L610_smooth_hop_exclusion_import` ABSENT while the THETA lead,
  L614, and spares s2–s4 are present; both pinned AND live `math/lemmas.md`
  link L610 to `L610_two_run_hop_ceiling`, corroborating the
  not-substituted disclosure. THETA's four verdict-riding source facts read
  directly from the pinned checker: docstring line 6 claims "all in exact
  integer/rational arithmetic" while section D computes `theta_star` with
  `math.sqrt`/`math.log2` and D2's pass condition is a float tolerance
  inside `report(...)`, which increments FAILURES and feeds
  `sys.exit(1 if FAILURES else 0)` — exit-relevant despite D2's own
  "(orientation)" label; E2 is literally `report(..., True, "by
  construction")`; the `corridor` list holds the ten advertised pairs of
  which (2,2), (1,1), (3,2) violate `2^{c+h} < 3^c` (16>9, 4>3, 32>27 —
  exact); the "first APPLIED" wording (page line 531) and the
  "novelty unresolved" standing (lines 13/51) are both present as filed.
  (3) Load-bearing evidence re-run fresh in `tmp/audit/` from my own
  `git archive` extraction: the pinned author checker printed
  `CHECKS=10 FAILURES=0` with D2 passing on floats and E2 "by
  construction", and B1's own JSON prints `case_hq_3c: false` for exactly
  the three outside pairs — the author's output corroborates the finding;
  the THETA harness at its README command reproduced five PASS and
  `CHECKS=5 FAILURES=0` with every named failing input printed and the
  saturation seeds `2^N−{1,3,5}` at N=32,64; both absence legs reproduced
  `CHECKS=4 FAILURES=0`; the decoration hunt closed by feeding a PRESENT
  path as `--missing-path`: two FAIL lines, `CHECKS=4 FAILURES=2`, exit 1
  (`tmp/audit/negcontrol_audit.json`). The VW statement-fidelity log
  `harness/logs/theta/vw_statement_audit.txt` exists with carrier URLs,
  page-rendition hashes, and the read statement, matching THETA (d). No
  claimed-but-unexhibited attack found; no leg without a named failing
  input found.
- **Observations, not verdict-bearing:** (i) THETA (e) files the L601 dual
  reading explicitly and leaves classification to the commissioner —
  correct under the standing decision. (ii) The BANDFLOOR/L610
  artifact-level refutations judge the commissioning's frozen-path
  assertion, not any mathematics; the report says so in both verdicts, so
  the wording cannot be read as a mathematical kill.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  claim-bearing surface — no tracked project diff, no untracked project
  file outside the excluded memory wiki and node tree; the report and
  harness live under the node's own tree, outside this hash by design).
  Exact command run (with `NODE_DIR` set to this node's directory):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_unlock_wave/.fractal/main.collatz.g1.verify_unlock_wave/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_unlock_wave/.fractal/main.collatz.g1.verify_unlock_wave/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
