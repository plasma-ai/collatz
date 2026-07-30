---
name: audits
title: Audit ledger
desc: Per-iteration AUDIT verdicts on this node's central products.
tags: []
sources: []
created: 2026-07-30T23:09:20Z
updated: 2026-07-30T23:09:20Z
---

# Audit ledger

## claude-fable-5 — 2026-07-30T23:09:20Z — 71.1

- **Central product:** the verdict-bearing report at `report/report.md`
  (lots 1–2 of the six-lot docket filed; lots 3–6 explicitly not yet filed)
  plus the preserved harness under `harness/`.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason:** the report meets the contract for the filed lots, checked clause
  by clause: header block echoes the frozen-artifact block; Independence
  carries the four isolation results, the subscription removal, and the empty
  inbox UUID log; Harness index gives exact rerun commands; lots 1–2 each
  carry (a)–(e) and exactly one full-word verdict (36 lot headings, 6 per
  lot, mechanical count). Load-bearing evidence re-run fresh in
  `tmp/audit/`: `lot1_digit_reverse.py --alphabet-max 3 --hops 4` printed
  78,732 exact-tail cuts / 98,415 telescope checks with both mutations firing
  on all cuts; `lot2_backward_weld.py --max-modulus 63 --digits 6` printed
  26,780 paths / 562,380 run windows with three mutation families firing and
  the signed counterexample line. The author green gate re-run fresh from the
  extracted pin printed all eight `ok` legs and `EVIDENCE PASS`. The lot 2
  `refuted-as-stated` verdict was verified against the pinned bytes by hand:
  section (B)'s written hypotheses (`P >= 3` odd, `gcd(C,P)=1`) admit
  `C = -2`, "canonical strip" has no defining lower bound anywhere on the
  page (sole occurrence line 124–125), and at `P=3, C=-2, i=0, ell=1` the
  zero-run biconditional and `s_i < P` hold while the claimed run-end
  `[C·2^{-1}]_3 = 2 ≠ -1 = s_1` — a real counterexample to the statement as
  written, with the intended `C=C_N>0` corner application correctly reported
  as surviving. Neither report-killer present: the claimed attack is
  exhibited and reproduces; every verifier leg names a failing input and its
  mutations fire. The merge-base movement (pin `8ee55f15…` →
  `1ae4838c…`) was re-probed independently: the new base is exactly this
  node's own seed-init commit, absorbed by the parent via outward merges
  (`2a9149ad`, then parent HEAD `2d1cc5fb`), no merge commits and no foreign
  commits on this branch, pin resolves, extracted lead page SHA-256 matches
  `git show` at the pin — the standing pre-adjudication term's sanctioned
  case, proceeded through correctly. (e) for L568 re-read at filing-time
  parent HEAD `2d1cc5fb`: proved, tier 0, no stale mark — the report's
  dual-classification is honest. EXECUTE record stamped `71.1`; no `math/`,
  `wiki/`, or `helm/` writes in the tracked state; subscriptions and inbox
  empty at audit time.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-surface token: every artifact lives under the excluded node tree
  and memory, so the claim-bearing corpus surface is untouched), produced by:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool5/.fractal/main.collatz.g2p.verify_g2p_pool5`.
