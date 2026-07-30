---
name: audits
desc: |
  REVIEW's audit ledger: per-iteration central-claim verdicts with
  reasons and the audited-state fingerprints.
tags: []
sources: []
created: 2026-07-30T00:29:18Z
updated: 2026-07-30T00:29:18Z
---

# audits

## 25.1

- **Model stamp:** claude-fable-5 (Fable 5) — this session's stated identity.
- **Timestamp:** 2026-07-30T00:26:18Z.
- **Label:** 25.1.
- **Central claim:** L575's restated whole is a candidate proof — the cell
  valuation translation v_2(n Delta - 3^K) = v_2(n+1) holds under the
  displayed fence v_2(n+1) < A (with the honest equivalence 2^A ∤ (n+1) and
  n+1 < 2^A only sufficient), the corner caps (s_1 <= 74; s_2 <= 114 when
  s_1 <= 26; s_2 <= 190; h <= 138) stand under the corner discharge
  n+1 < 2^74 < 2^A, and the design fence carries the exact inequality
  2^{s_{m+1}+m} < 3^{s_m}(X*+2^m)+2^{s_m+m}. This is the load-bearing row:
  L573's staged candidate-relevance clause consumes exactly this fence.
- **Verdict: SURVIVED** — not refuted by this pass (hygiene, not a tier).
  Reasons: (1) the valuation identity re-derived independently in this seat
  (v_2(n·2^A) = A vs v_2((n+1)3^K) = t, distinct valuations iff t < A;
  the predecessor witness (1,3,7) sits exactly on the t = A seam and
  reproduces lhs=5 vs rhs=3); (2) the staged evidence re-run FRESH in this
  seat's own scratch (`tmp/review_rerun_L575/`) assembled from the exact
  post-filing byte state (tracked evidence + staged overlay): exit 0,
  27 PASS lines, final `L575 EVIDENCE: ALL LEGS PASS`, the killing-witness
  fixture line printed and read (`witness lhs=5, rhs=3, v_2(n+1)=A; fenced
  failures=0, size-non-equivalent probes=23304`); (3) the staged statement
  block read whole in this seat — every proof-prose fence present
  (valuation hypothesis displayed, corner discharge explicit, L229
  composition clause verbatim-in-kind); (4) spot-checks on the consumers:
  L573 quotes only the repaired fence (no refuted-original language),
  L574's census is a tested predicate (9654/741/0, (28,400) regressed).
  Record chain intact: all three records stamped 25.1, model stamps match
  the deployed pins (CONVERGE: claude-opus-5; RESOLVE: claude-fable-5).
- **Fingerprint addendum:** audited-state token
  `7ad0aca7e5d783231f6aca7b0341dfe38ab286e5`, computed after all filings,
  corrections, fold, and post-mortem, with the exact command:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.corner_statement_repairs/.fractal/main.collatz.g0.corner_statement_repairs && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.corner_statement_repairs/.fractal/main.collatz.g0.corner_statement_repairs/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.corner_statement_repairs/.fractal/main.collatz.g0.corner_statement_repairs/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
