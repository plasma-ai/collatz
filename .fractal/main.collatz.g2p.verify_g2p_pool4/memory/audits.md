---
name: audits
desc: |
  The audit ledger: one entry per iteration, appended by the attached
  AUDIT seat — model stamp, timestamp, iteration label, central product,
  verdict (REFUTED / SURVIVED / UNRESOLVED / NO-OP), reason, and the
  audited-state fingerprint.
tags: []
sources: []
created: 2026-07-30T16:11:53Z
updated: 2026-07-30T16:11:53Z
---

# audits

## 53.1

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T16:11:28Z
- **Iteration:** 53.1
- **Central product:** the verdict-bearing report at
  `.fractal/main.collatz.g2p.verify_g2p_pool4/REPORT.md` — scaffold (header
  block, Independence, Harness index, all 30 mandated lot headings, lots 2–5
  as 24 PENDING stubs) plus Lot 1 (L393(a)+(b) repaired) adjudicated with
  verdict `refutation-failed`, and the preserved disjoint harness at
  `.fractal/main.collatz.g2p.verify_g2p_pool4/harness/l393/`.
- **Verdict:** SURVIVED
- **Reason:** not refuted by this pass. Contract check clause-by-clause:
  header block names vehicle/branch/pin and every rooted path read
  (including the disclosed extra frozen read of the pre-repair steward
  report for the adopted harness's command vector — committed bytes at the
  pin, lawful); Independence carries the four PREPARE isolation facts, the
  subscription check, and the empty inbox UUID log; Harness index gives
  exact rerun commands; lot 1 (a) restatement is faithful to the statement
  of record, (b) files all 17 checklist items plus the two
  pointed-elsewhere disciplines with none silent, (c) re-derives three
  weakest steps (partition exhaustiveness via liminf=∞ ⇔ lim=∞; the
  fake-cell contradiction from L325(a),(c) boundedness x_p ≤ x_0·P_∞·2^W;
  the dip-cost chain P_p ≥ 2^(d−W)/x_0 with log(1+t) ≤ t giving coefficient
  3) — each verified correct by this seat's own reading, including the
  singleton-fake-cell countermodel that proves the repaired attribution
  ("partition alone") sound, (d) exhibits a four-part attack rather than
  asserting it, (e) checks L325 against the live parent ledger (proved,
  tier 1, no stale mark; no L581 citation, so no dual reading owed);
  exactly one verdict token in the file, spelled in full, in lot 1's
  verdict section. Fresh re-runs by this seat under `tmp/audit/`: the
  independent harness normal pass reproduced the report's exact counts
  (72,958 word-first rows, 16 semantic subsets, singleton-A independence
  witness, 128 certified log checks, max 99/160 Mercator terms, exit 0);
  five teeth re-run fresh all failed nonzero at their named sites
  (overlap_cell 1, demand_fake_empty 1 at the singleton-A countermodel leg,
  corrupt_affine 1 at the named recurrence row, dip-constant 100 exit 1
  with a certified violation at word p=29/W=6/d=11, log-terms-cap 1 exit 2
  loudly on cap exhaustion); the frozen author evidence quick mode printed
  `ALL CHECKS PASS (12 checks)`, exit 0. No leg passes regardless of the
  claim; no claimed attack is unexhibited. RECORD.md carries the live 53.1
  stamp; no file outside the node tree changed; subscriptions empty and
  inbox 0/0 at this seat's own check. Note for COMMIT (not a defect of the
  report): `harness/l393/__pycache__/` is a build artifact worth excluding
  from the commit surface.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  corpus surface — this node's products live under its own tree, excluded
  by design), via, run from the repo toplevel with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool4/.fractal/main.collatz.g2p.verify_g2p_pool4/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
