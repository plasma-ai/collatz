---
name: audits
desc: |
  REVIEW's audit ledger: per iteration, the central claim of record, the
  adversarial-audit verdict (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with
  its concrete reason, and the audited-state fingerprint appended after all
  writes.
tags: []
sources: []
created: 2026-07-29T20:07:39Z
updated: 2026-07-29T20:07:39Z
---

# audits

## Iteration 15.1

**Model stamp:** Claude Fable 5 (`claude-fable-5`).

- **Timestamp:** Wed Jul 29 20:07:00 UTC 2026
- **Iteration:** 15.1
- **Central claim:** the effective moving-threshold bridge-height law, in
  both currencies — (3.3) no bounded-bank (`m ≤ M`, `u ≠ 1`) endpoint return
  within `K_M(t_-)` hops of a late consecutive-pd stretch with minimum window
  exit height `t_-` (`K_M` explicit, linear slope `1/(22.5·C_M)`), and (3.5)
  none within `H_0^M(Q)` hops of a late pd anchor of clearance `Q`
  (`H_0^M(Q) ~ log_{5/2}(Q/C_M) → ∞` effectively) — at candidate-proof rung,
  import-conditional on the `u ≠ 1` face (the `u = 1` face on L328 alone),
  built as: ATTACK's W-uniform endpoint law (1.3) + CONVERGE's cross-window
  height recursion (H-REC)/(H-DROP) repairing the route's recorded
  obstruction (3.1). Staged at
  `tmp/attack/promote/moving_threshold_bridge_height/` +
  `tmp/converge/promote/moving_threshold_min_height_law/`.
- **Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).
  Reason, concretely: (i) I re-derived the load-bearing chain by hand from
  the drafts against the LIVE ledger rows — L578(c) `E < (3/5)(log2 x_e+1)`,
  L578(d) `τ < 90X + 45/ln2 + 15`, L578(a), L578(b)/(e)'s canonical witness
  identity `Q = 3δ' − 2τ`, L577's run law — checking (H-REC)'s constants
  ((L3−1)+log2(19/18) < 0.66298; O_i+δ_{i+1} < (455t_i+400)/3;
  t_{i+1} < 101.55t_i + 88.41), (H-DROP), (2.5)'s two-sided iteration,
  (2.6)'s `t_- > 1.63` proviso against the value floor `t_- ≥ log2 6 + 1`,
  (3.3)'s collision algebra (`2log2 H ≤ 1.5H` via max of `log2H/H` at
  `H = e`; `2.45 + 8.18H`; the `9C_M H` substitution leaving
  `−2.55C_M + 0.53 ≤ −1`), (3.4)'s `3^12 > 2^19` certificate, and (3.5)'s
  monotonicity window (`f'(t) > 0` for `t+1 > 3.61·C_M`, far below the
  `K_M ≥ 1` onset) — every step holds; (ii) fresh re-run of the staged
  evidence in my own scratch (`tmp/review/rerun/minheight`, digest
  `dcb0bbe1…` matching the staged copy): exit 0, 14/14 PASS, all five
  mutations fire with counts identical to the record
  (182087/44/24221/3/182087), printed thresholds identical to the draft's
  claims (`K_M(200C_M)=3 … K_M(10^4C_M)=437`; `H_0^M` 1/8/22/52/111;
  `K_1` 2/37/3997/3999995). No fence violation found (no reset-toll, no
  record-drop spend, no off-fiber/K5, no q_217; divergence only through
  L578(c)'s L29(i); TENDING quantifiers; H2-overlap recorded in the
  addendum §5). The c_6 prose erratum in CONVERGENCE.md B-9(ii)/STAGED_FIXES
  F2 (correct bracket: `L = 16629`, `c_6 ∈ (0.0110, 0.0113)`) is confirmed
  as RESOLVE recorded it; it is a record erratum, not a draft defect —
  filing follows RESOLVE_NOTES, never F2's numbers.
- **Record failures:** none — all three records current and correctly
  stamped (ATTACK `15.1`; CONVERGE `15.1` + claude-opus-5 matching the pin;
  RESOLVE `15.1` + claude-fable-5 matching the pin).
- **Fingerprint (audited-state token, computed after all writes):**
  `b0a633f1821fd645f350e53c6ec56fb6806ccb29`, via, from the worktree root:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.sparse/.fractal/main.collatz.g1.sparse/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.sparse/.fractal/main.collatz.g1.sparse/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
