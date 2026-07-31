---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration — model stamp, timestamp,
  iteration label, central claim, verdict (REFUTED/SURVIVED/UNRESOLVED/NO-OP)
  with concrete reason, and the audited-state fingerprint appended after all
  writes.
tags: []
sources: []
created: 2026-07-30T20:59:42Z
updated: 2026-07-30T20:59:42Z
---

# audits

***

## 60.1

Model stamp: Claude Fable 5 (`claude-fable-5`), as this session's own
identity states.

Timestamp: Thu Jul 30 20:59:19 UTC 2026

**Central claim:** the A1 storage identity — for every anchor prefix,
`R_j M_j = q_j n_j + c_j` (equivalently `Φ_j = n_j + Γ_j`), with the wrap
boundary classified (no anchor word wraps; equality excluded by `3 ∤ c_j`)
— the member of the pooled-gate family that members 3, 5, 10 and the
anchor-coordinate equivalence (N5) all lean on, filed PROVED at
candidate-proof rung with the mandatory cylinder-bridge insertion.

**Verdict: SURVIVED** (not refuted by this pass; hygiene, not a tier).

Concrete reason: (a) independent recomputation — I wrote a fresh checker
(`tmp/review/independent_a1_check.py`) that finds `n_j` by simulating the
shortcut map on candidate seeds (lazy parity-match; no cylinder algebra) and
extracts `c_j` from the simulated terminal value via (MASTER) (never the
deposit recursion); printed output read this pass: `PASS:
A1/Phi/no-wrap/3-nmid-c and Gamma increment law exact on 154 words
(independent orbit-simulation path)`. (b) argument walk — the repaired proof
(with RESOLVE's mandatory insertion) is sound: k = (R_j M_j − c_j)/q_j is an
integer in the prefix class; the parity vector of the first N_j steps is
determined by the residue mod 2^{N_j} over all of Z, so k ≤ 0 would make its
true orbit equal the affine image R_j > 0 while staying nonpositive
(T preserves Z_{≤0}) — contradiction; 0 < k ≤ M_j pins k = n_j. Wrap
equality would force q_j | c_j, excluded by c_j ≡ −M_{j−1}2^{d_j} (mod 3)
from (A-rec). ATTACK's original one-line jump ("the affine word identity
sends k to R") is a real gap CONVERGE caught; the filing carries the
insertion, so the filed claim is the repaired one.

Chain integrity this iteration: all three records stamped `60.1`;
CONVERGENCE's model stamp (claude-opus-5) matches the deployed
04-CONVERGE.md pin; RESOLUTION's (claude-fable-5) matches 05-RESOLVE.md.
No record failures. RESOLUTION spot-checked before filing on it (member 1
walked at full depth + fresh computation above; R1's Φ strict-monotonicity
claim independently implied by my check's strict-positive Γ increments plus
ladder monotonicity, both exact on 154 words).

**Fingerprint (computed after all writes):** `ddc6d209df726dbe890339ad20a1273c29753da0`

Exact command run (from the worktree root):

```bash
export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.routes/.fractal/main.collatz.g2p.routes/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
