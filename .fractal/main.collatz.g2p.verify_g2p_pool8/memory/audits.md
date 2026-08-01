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

## 142.2 — lot 2 (b) report sections + harness

- Model stamp: Claude (Fable 5), attached AUDIT seat.
- Timestamp: 2026-07-31T23:58:15Z
- Label: 142.2
- Central product: the lot-2 (b) sections of the verdict-bearing report
  `report.md` (L565 clause-(2) ST/LOW/HIGH split + financing-route split
  section) and the lot-b harness under `harness/lot_b/`.
- Verdict: **SURVIVED** — not refuted by this pass.
- Reason: contract-complete against `wiki/nodes/verify.md` for lot 2 —
  header block extended with the lot-2 pages/code trees read;
  Independence carries the 142.2 boundary facts (empty inbox UUID log
  included); all six lot-2 headings substantive; checklist covers all
  8 canonical modes + 8 named patterns + both pointed-elsewhere
  disciplines; exactly one verdict word in the lot-2 verdict section
  (`refuted-as-stated`, counts 1/0 verified mechanically; lots 3–6
  still PENDING with zero verdict words). Verdict-bearing attacks
  re-run fresh in `tmp/audit/142_2/`, judged on printed output:
  (1) `boundary_audit.py` printed the exact rational gap
  `468050000/1134186493431` vs filed `41267/100000000`, nonzero error
  `525975582923/113418649343100000000` — hand-verified by independent
  cross-multiplication (10^7·150658 − 10^5·15056439 = 936100000 over
  15056439·150658 = 2268372986862, reduced by 2), and the pinned route
  bytes (git show a2bc488a, sliver paragraph) assert verbatim "The
  slope gap 1/1.5056439 - 1/1.50658 = 0.00041267 is exact" — the
  falsification is faithful to the statement of record, licensed by the
  checklist's consequence-sentences-are-claim-surfaces pattern.
  (2) `independent_split_census.py` re-printed all filed tuples
  (103/251/1088 returned; A/B LOW/HIGH counts; HIGH weights 578,0,217;
  witness (1029,1079,29,46,18)) and its negative control rejected the
  577 mutation; source inspection confirms a genuine reverse-adjacency
  enumeration (returns→exits), structurally disjoint from the author's
  forward per-exit walk, with exit-uniqueness asserted. Dependency
  findings verified against the live parent ledger read-only: L341,
  L535, L536, L538 all tier 0 (load-bearing reads confirmed on the
  pinned sliver/split text at lines 49/63–74/84/193/272), so the (e)
  failure is real per the contract's tier-0-load-bearing rule;
  L325/L330/L343 tier 1 no stale mark; L683 tier 1→2 in-window and the
  dual reading is filed with FLOOR classified as terminology.
  Fences held: no math/wiki/helm writes (git status shows only
  node-seed paths), subscriptions empty, inbox 0 total, RECORD.md
  stamped 142.2 and fresh.
- Minor note (not verdict-changing): `boundary_audit.py`'s three
  power-balance asserts (1−3==−2 etc.) are constant identities —
  bookkeeping transcription of the report's section-(c) rederivation,
  not a discriminating check; the report's named-pattern-8 line "no
  such verifier leg" is defensible only because those asserts are
  labeled bookkeeping and bear no verdict weight, but a stricter
  reading would call them a decorative leg. Nothing rides on them; the
  verdict stands.

### Fingerprint (142.2, recorded last)

Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
the claim-bearing corpus surface is untouched; the report, harness, and
plan live under the excluded node tree, whose post-audit integrity is
the commissioner's to grade). Exact command run, from the worktree root,
with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool8/.fractal/main.collatz.g2p.verify_g2p_pool8`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool8/.fractal/main.collatz.g2p.verify_g2p_pool8/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool8/.fractal/main.collatz.g2p.verify_g2p_pool8/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

### Fingerprint (142.1, recorded earlier)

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
