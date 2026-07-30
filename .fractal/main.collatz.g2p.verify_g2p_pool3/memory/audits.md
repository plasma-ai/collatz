---
name: audits
desc: |
  The audit ledger: one entry per iteration AUDIT verdict on the
  iteration's central product, appended by the attached AUDIT seat.
created: 2026-07-30T12:35:40Z
updated: 2026-07-30T12:35:40Z
---

# audits

## Claude (Fable 5) — 2026-07-30T12:35:17Z — 46.1

- **Central product:** `REPORT.md` Lot 1 (L571) verdict-bearing sections —
  verdict `refutation-failed` — plus the three-leg harness under
  `harness/lot1_l571/`.
- **Verdict: SURVIVED** — not refuted by this pass, never "verified".
- **Reason:** The report is contract-complete for lot 1, checked clause by
  clause against `wiki/nodes/verify.md`: (a) faithful own-words restatement
  carrying every fence (witnessed inventory, no q=5/9 kill, finite depth);
  (b) all 16 checklist rows verdicted plus the two adjacent disciplines
  filed outside the rows; (c) three weakest steps re-derived (the compound
  member price, per-family reverse word coding, exceptional-set survival
  through the Farkas closure) — the Farkas weights (1, L-1, K, K(L-1)) and
  the compound cancellation re-derived by hand at this seat and confirmed;
  (d) strongest attack exhibited, not asserted — the dropped-fifth-row
  mutation executed fresh here and printed the surviving coefficient
  `(1, -1)`; (e) live-ledger read re-run fresh at this seat:
  `id=L167 area=g0_cycles status=proved tier=1 lean=`, no stale mark, sole
  consumed premise. All three harness legs re-run fresh from their exact
  README commands, judged on printed output: `predicate census PASS` (15
  cells, 342426 scaling memberships, 13/512 and 170 mod 512 reproduced),
  `reverse/affine PASS` (196596 words, 7200 signed affine/label checks, 288
  invariant slices), `Farkas/survival PASS` (K=2..12 + compound
  cancellations, 720 CRT slices) — every printed count matches the report.
  Author frozen evidence re-run fresh: `ALL CHECKS PASS (12 checks)`. All
  three legs blob-bind to the pin before checking; no float usage on any
  claim value; census densities spot-checked by hand against the claimed
  cost formulas (3/128, 5/512, 65/131072). Report-killer hunt: no claimed
  attack lacks its exhibit; no leg passes independently of the claim
  (expected values derive from the claim's formulas, actuals from disjoint
  routes; failing inputs named in print). Containment correction verified:
  no root-level `harness/` remains; `git status` shows only the node seed.
  Lots 2–4 stubs carry no verdict words. Independence facts in the report
  match `memory/isolation.md` and fresh command output (inbox 0 total,
  subscriptions empty, merge-base = pin, parent advanced without any byte
  entering this branch).
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty
  hash — the entire claim-bearing surface lives under the node tree, which
  the token excludes by design; the corpus surface is untouched). Exact
  command run, from the worktree root with
  `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool3/.fractal/main.collatz.g2p.verify_g2p_pool3`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool3/.fractal/main.collatz.g2p.verify_g2p_pool3/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool3/.fractal/main.collatz.g2p.verify_g2p_pool3/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
