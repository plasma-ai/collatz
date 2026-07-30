---
name: audits
desc: |
  REVIEW audit ledger: one entry per iteration — model stamp, timestamp,
  iteration label, central claim, verdict (REFUTED / SURVIVED / UNRESOLVED /
  NO-OP) with the concrete reason, and the audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-29T23:16:38Z
updated: 2026-07-29T23:16:38Z
---

# audits

## 22.1

Model stamp: Claude Fable 5 (`claude-fable-5`), REVIEW step 7, iteration 1.
Timestamp: 2026-07-29T23:15:40Z. Label: `22.1`.

**Central claim audited:** the (R-a) next-rung verdict — the next
supercritical convergent of log2 3 past (1054, 665) is (50508, 31867) with
D = 3^31867 − 2^50508 exactly 50491 bits; the prefix defect staircase
(minimised over all 50508 phases, exhaustive in L by monotonicity) is 0 for
L ≤ 50507, 1 for 50508 ≤ L ≤ 176250 = p + p′ − 1 (matching the CF
agreement-length prediction exactly), 2 at 176251; the exact cell ceilings are
b0 = 37633 (prefix cell (176250, 25781, 1); 37634 no-fire) and b0 = 125758
(shifted cell (1, 176249, 25782, 0); 125759 no-fire), both equal to the
ceiling law's integer forms — its third exact rung with no failure; and via
the lead's stage-2 pad conversion the mechanical-pad exclusion frontier
extends from 2^24699 to x_r < 2^125718, conditional on that conversion
(tier-0, unaudited) and on L261 Theorem A (tier 2, cited).

**Verdict: SURVIVED** — not refuted by this pass. Reason: I re-ran the
independent Theorem-Z leg fresh (`tmp/review/indep_z.py --stage all`, SHA-256
digest-matched to the staged `tmp/converge/promote/scripts/indep_z.py`,
exit 0, printed output read by me in this session): the 14-cell L261 fidelity
gate reproduces exactly with coarse rungs never firing, the recorded old
ceilings 208/11849/24739 reproduce at the reference script's cells, the
frontier-conversion gate (b0 = 24739 → 2^24699) holds, and every new-rung
number the verdict cites — staircase rows, L* = 176250 = predicted, both
ceilings with their fire/no-fire boundary pairs, law-form equality, frontier
2^125718 / 2^37593 — is printed by my own run. I additionally walked the
load-bearing steps of the staged proofs: Lemma A's integrality step
(D < 2^{M−b*} with both integers ⟹ 2^M − D·2^{b*} ≥ 2^{b*} > c_φ; maximality
kills b*+1) and the zero-row theorem's Farey-neighbor bound (a fraction
strictly inside (p/q, p′/q′) has N ≥ q + q′, contradicting N < q), plus the
A′ bridging arithmetic at k ∈ {2, 4} — all sound. This audit is hygiene at
tier 0; no tier is asserted. Chain of custody: ATTACK (Codex gpt-5.6-sol,
per CONVERGE's rollout attribution) → CONVERGE (claude-opus-5, matches pin,
independent third implementation + reference cross-check) → RESOLVE
(claude-fable-5, matches pin, third fresh-process reproduction + proof
walks) → this pass.

**Fingerprint addendum (computed after all REVIEW writes):** token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, correct
for this leaf: the tracked project diff is empty and every untracked project
file lives under the excluded node tree (`math/`, `wiki/`, `helm/`
untouched). Exact command run, from the worktree root, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.ra_rung_cell/.fractal/main.collatz.g2p.ra_rung_cell`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.ra_rung_cell/.fractal/main.collatz.g2p.ra_rung_cell/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.ra_rung_cell/.fractal/main.collatz.g2p.ra_rung_cell/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
