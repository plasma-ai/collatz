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
