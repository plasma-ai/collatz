---
name: audits
desc: |
  The node's audit ledger: one entry per iteration, appended by the attached
  AUDIT seat — model stamp, timestamp, iteration label, central product,
  verdict, reason, and the audited-state fingerprint token.
tags: []
sources: []
created: 2026-07-31T03:35:28Z
updated: 2026-07-31T03:35:28Z
---

# audits

## 78.1 — verify_wave3 four-lot docket report

- **Model stamp:** claude-fable-5 (attached AUDIT seat; detached EXECUTE was a
  different, cold session per the steward loop).
- **Timestamp:** 2026-07-31T03:35:28Z
- **Iteration label:** 78.1
- **Central product:** the four-lot verification report at `.fractal/main.collatz.research.verify_wave3/memory/verify_wave3_report.md` with harness `.fractal/main.collatz.research.verify_wave3/memory/harness/`.
- **Verdict:** SURVIVED — not refuted by this pass; "verified" is not claimed.
- **Reason.** Contract check clause by clause: all sixteen mandated
  second-level headings present in exact order; (a)–(e) per lot with all 16
  audit-checklist items itemized in (b) (the two pointed-elsewhere disciplines
  filed after the items, per the contract); up to three weakest steps
  re-derived per lot in (c); strongest attack exhibited, not asserted, in (d);
  verdict words spelled in full everywhere; header block carries vehicle,
  branch, pin, and rooted paths; independence section carries the four
  isolation facts from command output, the empty-subscription check, and the
  no-inbox-arrivals record. Load-bearing evidence re-run fresh in
  `tmp/audit/`, judged from printed output produced now:
  - Combined harness `run_all.sh` (fresh): exit 0, four `LOT_X_DISJOINT_PASS`
    sentinels, four `content mutation was rejected` rows; the five FAIL rows
    are the deliberately falsified mutation inputs — every leg has a firing
    failing input, none is decoration.
  - Lot A: pinned page line 493 carries the attacked sentence ("binding
    offset always a window endpoint (t = 0 at sigma = +1 ...)"); the
    counterexample was re-derived by hand from the author census's own
    semantics (inv_dp = 8 gives y_0 = [1·8]_13 = 8, multiplier-3 candidate
    z = [15]_13 = 2 with witness 3 < 13 guard-admissible and bound
    ceil(16/2) = 8 = y_0 legitimate; y_1 = [2·8]_13 = 3 caps every t = 1
    bound, so the exhaustive window aggregate 3 is attained only at interior
    t = 1). The fresh harness A3 row computes the same. Real, exhibited,
    unchecked by the author's CENSUS(iv).
  - Lot B: pinned `evidence/_index.md` (lines 96–102 region) says
    `three_twist.py` has "4 named checks"; the pinned script carries five
    substantive `check(` calls (lines 60/84/127/134/146) and a fresh run
    printed five PASS rows and `CHECKS=5 FAILURES=0`, `RESULT PASS`.
  - Lot C: pinned page line 419 "Full run under ten seconds." and pinned
    driver line 36 "well under a minute" confirmed unqualified; my own fresh
    timed frozen-byte run printed `real 161.89` with terminal `RESULT PASS`
    (EXECUTE measured 171.56) — counts survive, both timing sentences fail.
  - Lot D: fresh harness `LOT_D_DISJOINT_PASS` with the dropped-letter
    mutation firing (255 digit-formula failures, nonzero exit); the report's
    (c) re-derivations (all-low induction, boundary-law backward propagation,
    moving-modulus digit) check out as written.
  - (e): live ledger re-read fresh at audit time
    (`git show main.collatz.research:math/lemmas.md`, parent
    `275279c889eba98a504cc987e8cfe8780f3fccc1`, SHA-256
    `322cb92fb07db62851c9132e2c8a29c27411502f78cd47e99b14ad2bdd72f66b`,
    unchanged since EXECUTE's read): L146/L379/L577/L580/L582/L683 tier 1,
    L260/L261/L315 tier 2, L568/L600/L601 tier 0, L527/L529 open — matching
    every (e) reading in the report; the ledger's only `stale` marks sit on
    L302/L303, cited by nothing here.
  Neither report-killer found: no claimed-but-unexhibited attack, no
  regardless-passing leg. Candidate verdicts stand as filed:
  Lot A TRANSPORT2 refuted-as-stated (endpoint-binder consequence sentence);
  Lot B DRIFT2 refuted-as-stated (four-vs-five check-count reproducibility
  note); Lot C FLOOR2 refuted-as-stated (both runtime reproducibility
  sentences); Lot D ALET refutation-failed. These remain candidate verdicts
  for the commissioning parent and root countersigner; this audit asserts no
  tier.
- **Note (non-blocking):** the report's stated harness rerun command uses the
  scratch venv interpreter (`tmp/venv/bin/python`); the harness scripts
  themselves are stdlib-only and `run_all.sh` takes the interpreter as an
  argument, so the leg stays runnable with any Python 3 if scratch is
  cleared.
- **Fingerprint (last write):** audited-state token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash: the
  corpus surface outside the node tree carries no tracked diff and no
  untracked files. Exact command run, from the repo toplevel, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_wave3/.fractal/main.collatz.research.verify_wave3`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_wave3/.fractal/main.collatz.research.verify_wave3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_wave3/.fractal/main.collatz.research.verify_wave3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
