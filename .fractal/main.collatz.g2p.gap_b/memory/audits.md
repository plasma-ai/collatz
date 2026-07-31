---
name: audits
desc: >
  REVIEW audit ledger: per-iteration adversarial audit of the attack chain's
  central claim — model stamp, timestamp, iteration label, the claim, one
  verdict (REFUTED / SURVIVED / UNRESOLVED / NO-OP) with its concrete reason,
  and the audited-state fingerprint addendum.
tags: []
sources: []
created: 2026-07-31T15:17:36Z
updated: 2026-07-31T15:17:36Z
---

# audits

## 104.1

- **Model:** Claude Fable 5 (claude-fable-5), Claude Code REVIEW session
- **Timestamp:** Fri Jul 31 15:17:11 UTC 2026
- **Iteration label:** 104.1
- **Central claim audited:** the GAP B reload-ledger composite the route page
  leans on — (C1) the exact reload ledger on all-odd PT windows
  (3R = φ₀−φₙ+K−L; A₂₂ = 2T−n+N₁₁+δ; W := K+3X = 3A₂₂−φ₀+φₙ+L), (N1) the
  two-rail capital decision boundary (forced plus ride at d=2 φ≥4 with
  φ′=φ−3; dead cell at φ=3; twin ride at d=1 ψ≥3 with ψ′=ψ−2; forced d′=2 at
  ψ=2; depth-2 child undecided exactly at the 8 capital-2 keys), and (C3)
  the zero-gain family (φ≡1, j≡2, R=K=L=0, X=n, W=3n from the stated
  congruence) — jointly forcing the T3(c) verdict: the ledger balances
  exactly and no literal-fuel supply bound follows from T1+M2.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: a fourth
  independent code path written in this seat from the filed PT statement
  (`tmp/review/refute_check.py`, exit 0, printed output read) reproduced
  (A) every boundary clause on an exhaustive small sweep (odd b < 2^12,
  D ∈ 5..16, both depths) with zero violations, (B) exactly 8 capital-2
  keys, every one genuinely two-sided (opposite child parities at identical
  keys — undecidability witnessed, not assumed), (C) the zero-gain family
  regrown from congruence (13) alone at n = 8 and n = 64 (seed D = 20 and
  126, matching the minimal-D construction; all-odd, φ ≡ 1, j ≡ 2,
  canonical at every hop), and (D) all three ledger identities on 200
  adversarially generated all-odd windows from random states. One
  calibration note: my first run broke on my own T definition (I counted
  the terminal letter; the records define T over driving letters i < n —
  CONVERGE's N₂₁+N₂₂ = T derivation states it); the break was mine, not
  the chain's. The three records agree with each other and with my pass;
  all rungs honest (candidate proof / computational evidence / prose
  judgment, Tier 0 throughout); the bar verdict "GAP B not closed, ground
  gained" is exactly what the artifacts support.

### Addendum (COMMIT seat, same run)

The fingerprint token was never computed: REVIEW held it pending the
node's gate battery (`scripts/test.sh`, running in background), and the
step boundary killed both the battery and its monitor before the token
landed. Recorded at COMMIT: the tracked surface at commit time is
byte-identical in extent to what the audit covered (`git status` shows
the identical three modified files and five untracked paths; the
battery's partial run emitted nothing and modified nothing). No token
exists for this entry, so the finish gate reads this review as stale BY
RULE — which has no effect this run: the completion requirements are
unmet (GAP B neither closed nor walled, no stop order) and the node does
not finish. The next REVIEW computes its token after all writes, battery
included; run the battery to completion before the fingerprint, not
beside it.
