---
name: audits
desc: |
  REVIEW audit ledger — one entry per iteration: model stamp, timestamp,
  iteration label, central claim, verdict (REFUTED / SURVIVED /
  UNRESOLVED / NO-OP) with concrete reason, and the audited-state
  fingerprint addendum.
created: 2026-07-30T05:37:35Z
updated: 2026-07-30T05:37:35Z
---

# audits

## 32.1

**Model stamp:** Claude Fable 5 (`claude-fable-5`), REVIEW seat, attached.
**Timestamp:** Thu Jul 30 05:34:14 UTC 2026.
**Central claim audited:** the exact j = 8 finite frame rule R_8 — four
cases F_0/F_3/F_2/F_1 at depth r = 6 (m = 2), gcd(D_6, D_8) = 1, base
kept whole as K_{6,8}, one-step trades, every normalized monomial
< |D_8|/4 and C' != 0 by explicit valuation witnesses, hence
D_8 does not divide rho(w') for every letter-valid interior three-unit
configuration at j = 8 (candidate proof, author-recorded, tier 0).
**Verdict: SURVIVED** (not refuted by this pass — hygiene, not a tier).
Concrete basis: (1) this seat's own fresh re-run of
`rule_certify_j8.py` (digest `6f8bded1…` matched before running) into
`tmp/review/` — EXIT=0, report canonically identical to the booked
`rule_certify_j8_output.json`, `failures: []`, endpoint rows
599/291/84,588/27,342, 600/600 LCG + 4,449/4,449 structured rebuilds,
zero self-check failures — the fourth independent reproduction (ATTACK,
CONVERGE, RESOLVE, REVIEW); (2) this seat's own re-derivation of the
load-bearing steps: the Delta-rho seam-move formula (confirming
u_i = E_{S_i} - [d_i = -1] and CONVERGE's off-by-one finding against the
committed instrument convention), the m_2/m_3 minima table, the F_2
Archimedean bound row, and the F_2 unique-3-adic-minimum witness —
no disagreement found; (3) both inherited records valid (`32.1` stamps,
model stamps matching the deployed CONVERGE/RESOLVE pins). The verdict
is conditional on CONVERGE's mandatory statement repair (move-line
convention `(e_{S_i}, e_{S_i+1})`; tie-argument `e_{S_2} = 1`), which
this seat confirmed independently and applies in the staged dossier
this same step — the mathematics, terms, code, and numbers are
unaffected by the repair.

**Fingerprint addendum (computed after all 32.1 REVIEW writes):**
token `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-surface
hash: tracked project diff empty; every untracked file lives under the
excluded node tree — this iteration filed nothing into the corpus by
design, per the plan's continuation). Exact command run, from the
worktree root:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.wms_depth_collapse/.fractal/main.collatz.g0.wms_depth_collapse/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.wms_depth_collapse/.fractal/main.collatz.g0.wms_depth_collapse/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
