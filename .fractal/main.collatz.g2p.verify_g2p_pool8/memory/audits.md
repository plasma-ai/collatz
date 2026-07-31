---
name: audits
desc: |
  The in-loop AUDIT verdict ledger: one entry per iteration, model stamp,
  timestamp, iteration label, central product, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP), reason, and the audited-state
  fingerprint token.
tags: []
sources: []
created: 2026-07-31T23:30:56Z
updated: 2026-07-31T23:30:56Z
---

# audits

## 142.1 — lot 1 (a) report section + harness

- Model stamp: Claude (Fable 5), attached AUDIT seat.
- Timestamp: 2026-07-31T23:30:56Z
- Label: 142.1
- Central product: the verdict-bearing report `report.md` (lot 1 (a)
  sections + scaffold) and the lot-a harness under `harness/lot_a/`.
- Verdict: **SURVIVED** — not refuted by this pass.
- Reason: contract-complete against `wiki/nodes/verify.md` for lot 1 —
  header block, Independence (4 isolation facts + subscription check +
  empty inbox UUID log), all 38 mandated headings exactly once, lot-1
  (a)–(e) parts substantive, exactly one verdict word spelled in full
  (`refuted-as-stated`), per-asserted-result dispositions. Both
  verdict-bearing attacks re-run fresh in `tmp/audit/` and judged on
  printed output: (1) `mutation_gate.py` mutant printed 66/489/24736 in
  section (C), still `ALL PASS`, return code 0 — the exact-entering-point
  gate is non-exit-determining exactly as the report claims; the pinned
  gate `fires and b_max >= hp - 4` verified at the frozen bytes
  (intercept_uniform.py section (C)) and the evidence index's "checks the
  end-to-end entering-value points 67/490/24737" verified as the
  contradicted assertion; gate slack independently cross-checked at rung
  (19,12): threshold 61 vs true ceiling 67. (2) `independent_exact.py`
  re-run printed exact Stern–Brocot agreement, defects {0, N+1} on seven
  rungs, entering points 67/490/24737, and its negative controls —
  non-tautological, structurally disjoint (reverse generation + discovery
  vs typed ladder + forward comparison). Dependency findings verified:
  page `depends_on` lists L346/L320; page line 303 admits L346
  load-bearing in Theorem U; live parent ledger holds L346 and L320 at
  tier 0, L362/L363/L441 at tier 1, L261 at tier 2 — the (e) failure is
  real. Fences held: no tracked-file diff, scoped math/wiki/helm diff
  empty, subscriptions empty, inbox 0 total.
- Minor notes (not verdict-changing, for the next PLAN's awareness):
  restatement item 6 attributes the exact-point-gate claim to "the page";
  the gating assertion lives in `evidence/_index.md` item 3 (the page's
  own line 311 gating claim is about `ceiling_exact_points.py`'s pairs) —
  the checklist and strongest-attack sections attribute it correctly, and
  the lot covers both surfaces, so the verdict stands. RECORD.md's
  preflight line mentions crew outcome labels irrelevant to a verify
  node (template noise; absent from the report).

### Fingerprint (142.1, recorded last)

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
the claim-bearing corpus surface is untouched; the report and harness
live under the excluded node tree, whose post-audit integrity is the
commissioner's to grade). Exact command run, from the worktree root,
with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool8/.fractal/main.collatz.g2p.verify_g2p_pool8`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool8/.fractal/main.collatz.g2p.verify_g2p_pool8/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool8/.fractal/main.collatz.g2p.verify_g2p_pool8/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
