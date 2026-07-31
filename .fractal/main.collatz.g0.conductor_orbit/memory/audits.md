---
name: audits
desc: |
  The node's audit ledger: one entry per REVIEW pass — model stamp,
  timestamp, iteration label, central claim, verdict, and the
  audited-state fingerprint appended after all writes.
tags: []
sources: []
created: 2026-07-31T05:35:26Z
updated: 2026-07-31T05:35:26Z
---

# audits

## 83.1 — fixed-prime branch decision

- **Model stamp:** claude-fable-5 (Claude Fable 5), the REVIEW seat.
- **Timestamp:** 2026-07-31T05:35:00Z
- **Iteration:** 83.1
- **Central claim:** branch (b) of the conductor-discrepancy orbit route's
  posed sub-problem is landed as a tier-0 candidate — no function of the
  fixed-divisor orbit/order data (P = 44,835,377,399, G mod P,
  ord_P(G) = 22,417,688,699, index 2) can force the prescribed-window miss,
  witnessed by the same-conductor Delta > 0 pair (7,5) MISS / (9,5) HIT,
  with the certificate-availability criterion (max-gap iff; ell > |S|·W
  suffices, ell <= W forbids) as the exact admission price, and the L118
  twin control (pin 17 inhabited at all eleven divisors of D_5 above
  203,490) recorded beside it.
- **Verdict: SURVIVED** — not refuted by this pass. My own fresh
  implementation (`tmp/review/review_audit.py`, written from the committed
  `orbit_probe/orbit_compression.py` conventions, printed output read this
  session) independently reproduced every load-bearing number: the (7,5)
  census (7,295,302 site configurations, 32,444 state multisets, 31,939
  distinct pins mod P, 0 in-window, least 2,147,978), the gap spectrum
  (max 15,529,759; missed translates 38,793,475,555), the P-1
  factorization 2·7^3·953·68,581 with primality and exact order witnesses,
  the (9,5) HIT witness at sites (2142, 8845, 8876) — legal, nonadjacent,
  pin 2,212 mod P inside W_9 = 497,157,067 and 378,065,890,866,118,700 mod
  D_5 outside — the exact signs D_7 > 0, D_9 > 0, and the twin control.
  One defect found in my own audit script (it first counted site
  configurations against the state-multiset anchor), repaired in place;
  no defect found in the product. The audit chain upstream was intact:
  ATTACK/CONVERGE/RESOLVE records all stamped 83.1, model stamps matching
  their step pins, and RESOLVE's zero-mismatch settlement confirmed by my
  spot checks.
- **Fingerprint (computed after all writes):** `f510f058276b011d8810d86446611b312629fe9d`
  — exact command run, from the worktree root:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.conductor_orbit/.fractal/main.collatz.g0.conductor_orbit; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.conductor_orbit/.fractal/main.collatz.g0.conductor_orbit/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.conductor_orbit/.fractal/main.collatz.g0.conductor_orbit/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
