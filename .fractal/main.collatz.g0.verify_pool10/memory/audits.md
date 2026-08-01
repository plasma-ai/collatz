---
name: audits
desc: Audit ledger — one verdict entry per iteration on the central product.
created: 2026-08-01T00:20:21Z
updated: 2026-08-01T00:20:21Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 144.1

- **Timestamp:** 2026-08-01T00:20:21Z
- **Central product:** the lot 1 verdict-bearing report section at
  `report/report.md` (parts (a)–(e), verdict **refutation-failed**) with its
  keeper leg `report/harness/lot1_universal_ladder/verify_lot1.py` and
  `report/RECORD.md`.
- **Verdict: SURVIVED** — not refuted by this pass; never "verified".
- **Reason:** Contract check clause by clause: header block (vehicle, branch,
  pin, rooted paths), independence section (subscription table empty, inbox
  0 total, four PREPARE isolation facts as command output), (a) restatement
  with map convention, (b) all eight canonical modes plus all eight named
  patterns verdicted item by item with the two pointed-elsewhere disciplines
  addressed, (c) three weakest steps re-derived, (d) strongest attack
  exhibited with exact outputs, (e) dependency table against the live ledger
  read — all present; verdict words spelled in full. Fresh re-runs from my
  own scratch reproduced every load-bearing output exactly: keeper normal
  leg printed `EXHAUSTIVE_PREFIX_OK A=1..14 cells=105
  distinct_cell_words=32752 in_prefix_values=2272`, the exact corner margins
  (`466724291372925669367`, `523/500`, `18531/512`, `11549/512`,
  `9309817/19683000`, 8 rungs), `LOT1_REFUTATION_FAILED`, exit 0; all three
  planted controls (`closed-cap`, `wrong-anchor`, `wrong-rung`) exited 1
  with the exact witnesses the report quotes, and code inspection confirmed
  each control mutates a load-bearing value upstream of the same comparison
  the normal path uses (no tautological leg; an undetected control would
  exit 2 distinctly). Author engine rerun from frozen bytes printed
  `UNIVERSAL_LADDER_AUDIT_OK`, exit 0; its bare-`assert` gating (the
  `python3 -O` caveat) confirmed by inspection at lines 39–72. The corner
  cross-margin recomputed independently
  (`767*t0 - 500*X* = 466724291372925669367`). The (e) tier readings match
  my own sanctioned ledger read (L2 tier 2; L369/L370/L371 tier 1; no
  tier-0 load-bearing citation — the `T>t0` vs `T>=t0` reduction to tier-1
  data is sound). RECORD.md matches the report; `report/REPORT.md` resolves
  to `report/report.md` on this case-insensitive filesystem; gate battery
  green (exit 0); no tracked diff outside the node directory. Report-killer
  hunt: every claimed attack is exhibited and reproduces; every leg has a
  named failing input. No label correction required.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input
  hash — the tracked project diff is empty and every untracked project file
  lives under the excluded node tree, where the verify profile's report and
  harness sit outside this token by design). Exact command run, from the
  worktree root with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool10/.fractal/main.collatz.g0.verify_pool10`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool10/.fractal/main.collatz.g0.verify_pool10/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool10/.fractal/main.collatz.g0.verify_pool10/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

## Claude Fable 5 (claude-fable-5) — 144.2

- **Timestamp:** 2026-08-01T01:01:21Z
- **Central product:** the lot 2 verdict-bearing report section at
  `report/report.md` (parts (a)–(e), whole-lot verdict **refuted-as-stated**
  on Theorem 5(iii), per-theorem split with Theorems 1–4, 5(i),(ii),(iv), 6–7
  refutation-failed) with its keeper leg
  `report/harness/lot2_padic_depth_wall/verify_lot2.py` and the updated
  `report/RECORD.md`.
- **Verdict: SURVIVED** — not refuted by this pass; never "verified".
- **Reason:** Contract check clause by clause: header reconciled to "Lots 1
  and 2"; independence section extended with the lot 2 isolation recheck
  (four PREPARE facts + subscriptions/inbox as command output); (a)
  restatement faithful to the frozen page (I read Theorem 5 verbatim at
  frozen lines 236–252 — the report's reading of (iii) and its filed
  alternative reading are both honest); (b) all eight canonical modes plus
  all eight named patterns verdicted item by item, both pointed-elsewhere
  disciplines addressed; (c) three weakest steps re-derived; (d) strongest
  attack exhibited with exact outputs; (e) dependency table matches my own
  sanctioned `git show main.collatz.g0:math/lemmas.md` read (L2 tier 2;
  L370/L371/L5 tier 1; L573/L619 tier 0; L526 open), with the L573/L619
  dual readings properly filed. The refutation's every integer reproduced
  from my own independent computation: 3^46 = 8862938119652501095929 < t0 =
  11235001691093021257301; X* = 17233559145553948757361 < 2·3^46 with exact
  margin 492317093751053434497; quotient-exactly-1 pinning on (t0, X*];
  depth-45 odd witness pair (t0+2, t0+2+2·3^45) distinct, in-window,
  congruent mod 3^45 (killing all m <= 45 by residue coarsening, so least =
  46); the page itself prints 2·3^46 as the (iv) period beside X*, the
  comparison the author never made. Theorem 4 arithmetic verified against
  the frozen pivot row (91k−2a = 196311882671417699093; shortfall inside
  (28.70, 28.71); a²−2(k+1)² = 2558389371806087854029259416928767809 > 0).
  Fresh keeper reruns from my own scratch: normal leg printed the exact
  eight lines ending `LOT2_REFUTATION_VERIFIED theorem=5(iii)
  corrected_window_pinning_depth=46`, exit 0; all four controls under
  `python3 -O` printed their exact CONTROL_DETECTED witnesses and exited 1;
  gating is explicit-exception (AuditFailure), undetected controls exit 2,
  no author imports; constants match the frozen page. Author engines rerun
  fresh from frozen bytes: main.py 19/19 `status=pass` exit 0;
  resolve_check.py 12/12 `status=pass` exit 0 with R9's exact deficit line
  rejecting the unsafe 9.8156e19/28.71 readings; sieve_calibration.py rows
  match the page's calibration claims and its terminal `status=pass` is
  confirmed unconditional by code inspection (`print("status=pass");
  return 0` — the report's decorative-gating finding stands). The missing
  `X* < 2·3^46` comparison confirmed absent from both math engines
  (resolve_check.py:412 checks only `3^47 > X*` and `3^46 < t0`;
  main.py:611 only `47 <= A//6`). RECORD.md lot 2 row matches; lot 1 filed
  body untouched (only the three header lines rewrote); gate battery green.
  Report-killer hunt: the claimed attack is exhibited and reproduces
  exactly; every keeper gate has a named failing input (the four controls).
  One observation, not a refutation: the `over-cover` control's detecting
  require is control-only code — though it consumes the same
  `image_mod(8,5,13)` object the normal path checks via `missing == (0,)`,
  so it cannot pass vacuously; report (d)'s "all on normal decision paths"
  is a hair stronger than the code for that one control.
- **Defect corrected (out-of-lane ledger rewrite):** the EXECUTE seat
  rewrote this audits ledger, deleting the 144.1 entry (model stamp,
  timestamp, verdict, reason, fingerprint, and exact command) in a
  "timeless memory" fold. This file is the AUDIT seat's per-iteration
  verdict ledger by step-canon mandate (entry format: model stamp, `date
  -u`, iteration label, verdict, fingerprint) — the specific canon
  overrides the general memory-timelessness doctrine here, and the
  fingerprint trail is load-bearing for the finish gate. Corrected by
  restoring the 144.1 entry verbatim from HEAD
  (`git show HEAD:...memory/audits.md`) and appending this entry after it.
  The report product itself is unaffected.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input
  hash — the tracked project diff is empty and every changed or untracked
  file lives under the excluded node tree, where the verify profile's report
  and harness sit outside this token by design). Exact command run, from the
  worktree root with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool10/.fractal/main.collatz.g0.verify_pool10`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool10/.fractal/main.collatz.g0.verify_pool10/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool10/.fractal/main.collatz.g0.verify_pool10/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
