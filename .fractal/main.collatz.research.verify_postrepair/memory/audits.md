---
name: audits
title: Audit ledger
desc: |
  Per-iteration AUDIT verdicts on this node's central products: model stamp,
  timestamp, iteration label, product, verdict, and fingerprint token.
tags: []
sources: []
created: 2026-07-30T22:51:45Z
updated: 2026-07-30T22:51:45Z
---

# Audit ledger

## 63.1 — five-lot verification dossier

- **Model stamp:** Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-30T22:51:11Z.
- **Iteration:** 63.1.
- **Central product:** `memory/verify_report.md` — the five-lot verification
  dossier (A/TRANSPORT refuted-as-stated, B/BARRIER refutation-failed,
  C/STEPCL refutation-failed, D/DRIFT refuted-as-stated, E/FLOOR
  refuted-as-stated) with its harness under `memory/harness/`.
- **Verdict: SURVIVED** — not refuted by this pass. Reason, from fresh
  artifacts, not the record's self-assessment:
  - Contract: all 19 mandated H2 headings present in order; (a)–(e) labeled
    per lot; (b) item-by-item over all 8 canonical modes, 8 named patterns,
    and the 2 pointed-elsewhere disciplines with not-applicable filed as
    verdicts; verdict words spelled in full throughout; header block echoes
    the frozen-artifact block; independence section carries the four
    isolation facts, the empty-subscription check, and the empty-inbox log.
  - Load-bearing findings re-verified against pinned bytes at
    `cfc37e3c8924eb6e78bffca9d633a8fa09be3c10`: Lot A — `loss_law.py` lines
    163/166 loop `i in range(0,31)`, `j in range(0,Tk+1)` against the page's
    advertised box `i <= 40, j <= 4000` (page lines 455–456); float
    bit-length ratios vs literal `0.7` (lines 189–199) against the "exact
    integers throughout" description; the exponent sentence (page lines
    465–467) contradicted by its own census cell (floor 236, 236·13 = 3068 ≠
    7153). Lot D — the displayed turn equality (page line 294) reduces, given
    the definitional conductor congruence, to `3^S ≡ 1 (mod D_p)`;
    independently confirmed false by direct modular arithmetic:
    `2^{-65} ≡ 3^{-58}·2^{27} ≡ 389916709272 (mod 1738366812781)`, with the
    page's right side off by exactly `3^{17}`. Lot E — the unfenced universal
    consequence sentences confirmed on the pinned page (the fence appears
    only at the later method-class sentence); the pinch conclusion confirmed
    NOTE-only in `new_work.py:327`; the sparse-block Liouville
    counterexample's arithmetic (B = 5 + (2/9)·Σ(8/9)^{M_j}, exact reduced
    denominator 9^{M_j+1}, tail < 2(8/9)^{M_{j+1}} < q_j^{-j}) re-derived by
    this seat and found correct.
  - Fresh re-runs from the preserved harness at the stated rerun commands
    (logs in `tmp/audit/lot_*.audit.log`): all five legs exit 0 and print
    `LOT_A_RESULT=refuted-as-stated`, `LOT_B_RESULT=refutation-failed`,
    `LOT_C_RESULT=refutation-failed`, `LOT_D_RESULT=refuted-as-stated`,
    `LOT_E_RESULT=refuted-as-stated`, reproducing the exact witnesses.
  - Report-killers hunted, neither found: every claimed attack is exhibited
    with exact numbers, and the legs are red-capable — Lot D's leg fails
    unless exactly the two nonaccidental false turn equalities are found;
    Lot A's leg asserts both filing defects against the frozen source; the
    `math` module usage in the harness is `gcd`/`lcm` only (exact).
  - (e) checked live: every tier cited in the report (L175/L261/L315 tier 2;
    L5, L16, L19, L26, L27, L31, L33, L34, L35, L38, L49, L62, L96–L101,
    L118, L146, L147, L167, L328, L683 tier 1; L337, L545, L568, L577, L580,
    L600, L601 tier 0; L419 refuted; L527 open) matches
    `git show main.collatz.research:math/lemmas.md` at audit time; the
    ledger bytes' SHA-256 equals the report's recorded
    `257e8fde4c020b0baa392eb0afa1a75e69e1b7762ed5f9c17b19b89f65d20c56`;
    parent tip unchanged at `44df22cd23c45e16d30051fb45a7cb5b8b16f003`.
  - Fences: all three EXECUTE commits touch only
    `.fractal/main.collatz.research.verify_postrepair/`;
    `wiki lint --path=memory` prints `No issues found`; the work record
    carries the `63.1` stamp; inbox remained sealed at 0 total.
- **Label corrections:** none required — no tracked text overstates the
  evidence.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input
  hash: the claim-bearing corpus surface outside the excluded memory wiki and
  node tree is untouched — clean tracked diff, no untracked project files).
  Exact command run, with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_postrepair/.fractal/main.collatz.research.verify_postrepair`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_postrepair/.fractal/main.collatz.research.verify_postrepair/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_postrepair/.fractal/main.collatz.research.verify_postrepair/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
