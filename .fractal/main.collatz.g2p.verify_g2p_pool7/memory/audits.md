---
name: audits
desc: |
  The attached AUDIT seat's verdict ledger: one entry per iteration,
  landed before COMMIT consumes it — model stamp, timestamp, iteration
  label, central product, verdict, reason, and the audited-state
  fingerprint.
tags: []
sources: []
created: 2026-07-31T13:53:04Z
updated: 2026-07-31T13:53:04Z
---

# audits

## 105.1 — report.md lots 1–2 (filed verdicts) — SURVIVED

- Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
- Timestamp: 2026-07-31T13:52:22Z
- Iteration label: 105.1
- Central product: the verdict-bearing report at
  `.fractal/main.collatz.g2p.verify_g2p_pool7/report.md` — lots 1
  (`goc_T1_coset_clause_and_bridge`) and 2 (`goc_period32_boundary`) filed
  `refuted-as-stated`, lots 3–6 pending with no verdict tokens — plus the
  harness under `.fractal/main.collatz.g2p.verify_g2p_pool7/harness/`.
- Verdict: **SURVIVED** — not refuted by this pass, never "verified".
- Reason, from fresh artifacts and re-runs (all printed output produced
  this AUDIT, under `tmp/audit/`):
  1. Contract check clause by clause: header block (vehicle/branch/pin/
     rooted paths) present; (a) own-words restatements; (b) 16 checklist
     items per filed lot covering all 8 canonical modes + 8 named
     patterns, n/a filed as verdicts, the two pointed-elsewhere
     disciplines addressed; (c) three weakest steps re-derived with the
     actual algebra per lot; (d) strongest attacks exhibited with
     concrete witnesses, not asserted; (e) live-ledger reads quoted
     (parent commit `612956f914b9df5efccc34c33508f15a4df57634`),
     batch-internal ordering stated (lot 2 cites failed lot 1 and
     pending lot 3); Independence section carries the four isolation
     results + empty inbox UUID log; Harness index names every path
     with exact rerun commands and the exact-arithmetic discipline;
     verdict words spelled in full, exactly one per filed lot, none in
     pending lots. Mechanical checker re-run fresh: PASS (38 headings).
  2. Load-bearing legs re-run fresh, exit 0 with the exact claimed
     summaries: lot 1 `independent_coset_bridge.py` (378 bridge blocks,
     14 patterns, 10,108 reachable-state checks, 5 proper-coset
     patterns, ord_{3^v}(2) v=1..9); lot 2
     `independent_period15_boundary.py` (census match L=15..32, 8,100
     transversal cases, brute 2^15 masks reproducing
     129/116/756/506/250/4176, zero survivors/unresolved). Both
     mutation teeth re-run fresh and exit 1 at their named failure
     points (lot 1: coset membership at (1,2,2,2,2), M=3299; lot 2:
     census falsification 1934 vs 1935) — the legs are
     exit-determining, not decoration. All five pinned author gates
     re-run green via `rerun_pinned_author_gates.py`.
  3. The verdicts' load-bearing FACTS verified from committed bytes by
     this seat directly: (i) the actual bridge page
     `shift_coordinate_constant2_kill` (sibling lead, §5 = the
     corrected periodic bridge) declares "(PT) governs the canonical
     representative unconditionally" as a STANDING HYPOTHESIS consumed
     from the out-of-batch `parity_transfer_law` lead, which has no
     live-ledger row (0 grep hits in
     `git show main.collatz.g2p:math/lemmas.md`) — lot 1's (e) failure
     is real; (ii) the criterion page's own Evidence block confirms the
     committed gates stop at the full period-15 row + period-16 census,
     with the 9–14 full sweeps and all 16–32 heavy sweeps "the campaign
     scratch records'" / "exceed any bounded gate" — lot 2's missing
     committed proof object for the period-32 product is real; (iii)
     the period-30 figures the attack cites (975,915 exact pairs,
     233,539,848 candidate orbits) are on the frozen page (line 210);
     (iv) `periodic_conductor_order_import` has no numbered §5 — the
     PLAN's bridge-page misidentification was real, and EXECUTE
     disclosed it in the report header and audited the semantic
     dependency instead of silently substituting or papering.
  4. Verdict-word logic audited: both `refuted-as-stated` tokens rest
     on the contract's own rules — (e)'s "a tier-0 load-bearing
     citation fails the claim's audit outright" and the mission's
     "unproved load-bearing step" success criterion — with each verdict
     sentence honestly separating what survived (the conditional coset
     algebra; the full period-15 row and procedure) from what fell (the
     stated products at their commissioned strength). The report
     exhibits real attacks that failed and names why; it is not void.
  5. Fence check: tracked diff touches only
     `.fractal/main.collatz.g2p.verify_g2p_pool7/memory/_index.md`;
     all untracked files live under the node tree; no `math/`, `wiki/`,
     `helm/` writes; subscriptions empty; inbox 0 total, seal intact.
- Note for the next PLAN (not a defect in this product): the lot-1
  section of the 105.1 plan misnamed the bridge page
  (`periodic_conductor_order_import`); the report's header carries the
  dual reading. Future lot briefs should name subjects from the frozen
  Dependencies blocks, verified at PLAN time.
- Fingerprint (audited-state token, recorded after all writes):
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-stream hash,
  correct here: every product of this iteration lives under the node
  tree, which the token excludes by design, so the corpus claim-bearing
  surface is certified untouched. Exact command run from the worktree
  root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7 && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool7/.fractal/main.collatz.g2p.verify_g2p_pool7/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
