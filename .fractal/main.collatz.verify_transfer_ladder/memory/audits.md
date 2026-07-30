---
name: audits
desc: The in-loop audit ledger — one verdict entry per iteration's central product.
tags: []
sources: []
created: 2026-07-30T20:01:17Z
updated: 2026-07-30T20:01:17Z
---

# audits

***

## claude-fable-5 — Thu Jul 30 20:01:17 UTC 2026 — 57.1

- **Central product:** the verdict-bearing verification report
  `REPORT.md` (node dir), Lots 1–2 of the transfer-ladder docket, each
  closed `refuted-as-stated`, with keeper harnesses
  `harness/exact_transfer_audit.py` and `harness/reproducibility_audit.py`
  and `RECORD.md` pointing at sections and legs.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified".
- **Reason (what was re-run fresh in `tmp/audit/`, judged by printed
  output):**
  1. Fresh `git archive` extraction of both lots; keeper
     `exact_transfer_audit.py --max-n 6000` rerun printed the identical
     verdict-bearing lines: Lot 1 stall
     `r_75=r_76=50549900000907449615000653288161807513069645792263573402069269217279`,
     contracting period `(d,g)=(1,2)` fixed point `3/5`, band 5927,
     `j=81`, Lot 2 counts `2768`/`2995/5927`/bits `16326/16324/16298`.
  2. Frozen `mantissa_layer.py` rerun fresh: printed `16000` hops, `1088`
     words, `6487200` odd seeds vs pinned advertised `8,000`/`270`/`231,672`
     (read from pinned bytes directly); fresh `report.json` carries
     `"arithmetic": "exact int/Fraction, no floats"` beside float
     `336.5685729980469`.
  3. Frozen Lot 2 `main.py --max-n 6000` rerun fresh: `PASS` line printed;
     fresh `report.json` contains 0 hits for the ten lead tokens
     (`2995`, `16326`, `16324`, …) against the pinned "Every number the
     lead states is printed or written" sentence.
  4. `reproducibility_audit.py` rerun against MY fresh outputs: all three
     defects exhibited.
  5. Red-gate mutant (`red_fires += 0`, one-line diff verified against
     pinned bytes) rerun fresh: still `OVERALL PASS` — the ungated family
     exhibit is real.
  6. Injected-failure legs `band` and `affine` rerun fresh: both fail on
     their named exact inputs (`j=81`; `(9,4,5,3,8)` mutant RHS `35`) —
     the legs are not decoration.
  7. Live ledger read myself (`git show main.collatz:math/lemmas.md`):
     L579/L568/L573/L205 tier 0, L260 tier 2, L683/L325/L379 etc. tier 1,
     L527/L528/L529 open — matching both (e) sections; pinned pages carry
     the attacked sentences at the cited spots (Lot 1 strict-rise and
     cycle-closure sentences; L579(iv)–(vi) consumption; Lot 2 "now
     excluded" citing `band_to_digit_transfer`).
  - Contract check: header block, Independence (four isolation results as
    command output), per-lot (a)–(e) with 16 checklist items each,
    verdict words spelled in full, disjointness named (certified-log
    intervals / balanced product tree / Newton–Hensel terminal inversion /
    downward truncation vs the lots' forward routes), batch-internal
    dependency rule applied to Lot 2(e) as verify.md states it. RECORD.md
    stamps and pointers verified. No report-killer found: every claimed
    attack is exhibited and reproduces; no tautological leg found.
- **Fingerprint (audited-state token, computed after all writes):**
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash: the
  claim-bearing corpus surface outside the node tree is untouched, as a
  verify steward's must be. Exact command run:

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder"
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_transfer_ladder/.fractal/main.collatz.verify_transfer_ladder/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
