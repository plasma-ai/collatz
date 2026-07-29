---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration — model stamp,
  timestamp, iteration label, central claim, verdict
  (REFUTED/SURVIVED/UNRESOLVED/NO-OP) with the concrete reason, and
  the audited-state fingerprint appended after the wrap-up.
tags: []
sources: []
created: 2026-07-29T14:20:00Z
updated: 2026-07-29T14:20:00Z
---

# audits

## 3.1

- **Model:** claude-fable-5 (Claude Fable 5), attached REVIEW seat.
- **Timestamp:** 2026-07-29T14:21:38Z
- **Iteration:** 3.1
- **Record stamps:** all three records current (`3.1`); CONVERGENCE.md
  stamp claude-opus-5 and RESOLUTION.md stamp claude-fable-5 both match the
  deployed step pins; ATTACK's served model verified by CONVERGE from the
  codex rollout (gpt-5.6-sol, matching its pin). No record failures.
- **Central claim audited:** R1, the bounded-recycling exclusion (proposed
  L579) — no divergent positive T-orbit has an infinite anchor tail with
  gaps ≤ G and mantissas ≤ M, for any G, M, fence-free; windowed form
  unconditional. Chosen because it is the iteration's lead finding and its
  least-passed claim: authored by RESOLVE itself, so unlike A2/N1 (two
  independent walks) it had zero non-author passes before this audit.
- **Verdict: SURVIVED** — not refuted by this pass; hygiene, not a tier.
  Reason: I re-derived the full assembly from the draft independently —
  the LTE sparsity lemma (v_3 of the differenced THEOREM U instances;
  ord(2 mod 3^k) = 2·3^{k−1}), the depth pinch and its strict-increase
  induction (d' > L3·d − G − log2 M > d above D_0; upper leg needs
  2^g ≤ 3^d, granted by d_N > G), the pigeonhole on |S|²·G hop types with
  correct window bookkeeping (P+1 hops, mantissas m_N..m_{N+P+1}), solution
  distinctness from strict depth increase (no value-distinctness needed —
  the windowed form is genuinely hypothesis-free), the v_3(μ) degenerate
  branch carried by the 3^{v_3(μ)+1} factor with 3^{v_3(μ)} ≤ M, and the
  exponential-vs-linear collision 2·3^{d_N−1} ≤ M·(L3^{P+1}(d_N +
  2·log2(M+1)) + G) — every step holds; the +G is slack. Fresh re-run of
  the evidence from a digest-verified copy (sha256 434b7b79…aa0d):
  printed `ALL RESOLVE CHECKS PASS`, exit 0, results JSON byte-identical
  to RESOLVE's stored run; printed stretch/threshold numbers match the
  record (P = 25/50/588, d* ≤ 17/28/261, longest stretches 3/3/9).
- **One defect found (wording, fixed at filing):** R1(v)'s prose gloss
  "the bank along a gap-bounded stretch through depth d must exceed
  const·√(d/G)" is derivable only under the reading "a stretch of length
  > ⌈B/2⌉²·G whose FIRST depth is d" (via d*(G,B) ≈ 0.42(B/2)²G); as
  glossed it could be misread as a reached-depth bound, which would be
  √(log d), not √d. The filed statement pins the first-depth reading.
- **Upstream chain state:** CONVERGE held all 15 attack claims (one split:
  LITERATURE transcription NOT VERIFIED, scout-routed) and added W1/W2/W3
  walls + N1/N2/N3; RESOLVE spot-checked CONVERGE (digest-verified re-run,
  byte-identical output), full-depth-verified the ground its finish stands
  on (18 checks incl. the root-charged 2^N−3/2^N−5 skeletons), and found
  no disagreement with any inherited verdict. RESOLUTION.md spot-checked
  by me per movement two: its §4 A2/N1 verdict re-confirmed by my fresh
  re-run above (same probe carries those checks; S7 legs green in the
  printed output).

### Fingerprint addendum (3.1)

- **Audited-state token:** `a34b6c593c3d2c1616d043c98153389190a51d84`
- **Command as run** (from the worktree root, `NODE_DIR` set to this node):

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1/.fractal/main.collatz.g1/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
