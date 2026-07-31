---
name: audits
desc: |
  The attached AUDIT seat's verdict ledger: one entry per iteration,
  landed before COMMIT consumes it — model stamp, timestamp, label,
  central product, verdict, reason, and the audited-state fingerprint.
created: 2026-07-31T11:30:42Z
updated: 2026-07-31T11:30:42Z
---

# audits

## claude-fable-5 — 2026-07-31T11:30:03Z — 98.1

- **Central product:** `REPORT.md` at the node root — the one-lot
  independent adversarial audit of the scout's ratio-corridor TIF kill
  candidate, closed `refutation-failed`, with `RECORD.md` pointing at the
  verdict section and the keeper leg
  `harness/ratio_corridor_audit.py` / `harness/output.txt`.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified".
  Grounds, each from my own printed output in `tmp/audit/`:
  1. Contract check clause by clause against `wiki/nodes/verify.md`:
     header block (vehicle, branch, pins 02a6bcdb + e6870cdc, rooted
     paths), (a) whole-statement restatement with quantifiers/fences and
     a statement-fidelity verdict vs the committed row, (b) all 8
     canonical modes + all 8 named patterns each with an explicit
     verdict and the two pointed-elsewhere disciplines pointed, (c) five
     weakest steps re-derived (summation-by-parts identity, unique
     first-tail valuation, same-numerator Archimedean bound, corridor
     DIV*/WordH1 membership, prefix stability — each re-checked by me
     against the displayed algebra and found exact), (d) attacks
     exhibited with printed output + exact rerun command, (e) dependency
     check at the live ledger, Independence section complete, verdict
     word spelled in full. No missing part; not void.
  2. Fresh re-run of the verdict-bearing keeper at its stated command
     (scratch venv, 90s timeout): printed `PASS total_checks=27403`,
     byte-identical to `harness/output.txt`
     (`tmp/audit/keeper_rerun.txt`, diff printed `OUTPUT_IDENTICAL`).
  3. Report-killer hunt: every attack claimed in (d) maps to a printed,
     reproduced leg (no claimed-but-unexhibited attack). No tautological
     leg: my own AST scan printed `float_constants: 0` and per-leg
     `audit.require` counts 7/5/6/7/7/7 (+4 in `h1_formula_check`);
     `main()` refuses a leg whose docstring lacks a failing-input
     contract; the hunt leg raises on a bounded-height rational residue
     match, on Arch/valuation non-separation, and on an empty
     enumeration, and its hostile-prefix check requires both the delay
     AND the recovery.
  4. Dependency re-read from `main.collatz:math/lemmas.md` at parent tip
     `6b38cf3451f33071e9edb484f8c7f2d749120905`: L260 proved tier 2,
     L261 proved tier 2, L527 open no tier, L601 proved tier 0 — exactly
     as (e) reports, with the L601 dual reading properly filed for the
     commissioner.
- **Scope note:** this seat audited the report, not the candidate from
  scratch; the pass earns no tier and promotes nothing. The finite hunt's
  stated box (|a| <= 4096, odd b <= 31, 192 bits, 222 schedules) is
  honestly fenced in the report and README.
- **Fingerprint** (command text as run, recorded verbatim below):
  token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the claim-bearing
  corpus surface outside the node tree and memory is empty, as expected
  for a verify steward whose whole product lives under its node
  directory.

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_ratio_corridor2/.fractal/main.collatz.verify_ratio_corridor2/memory" ":(exclude).fractal";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_ratio_corridor2/.fractal/main.collatz.verify_ratio_corridor2/memory" ":(exclude).fractal" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
