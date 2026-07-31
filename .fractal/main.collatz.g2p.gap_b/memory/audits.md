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

## 104.2

- **Model:** Claude Fable 5 (claude-fable-5), Claude Code REVIEW session
- **Timestamp:** Fri Jul 31 17:56:01 UTC 2026
- **Iteration label:** 104.2
- **Central claim audited:** C1/(T6) — the parity-window transfer identity:
  on gap-one block words, `b_N = G_N = (x_N^min + 1 + 3^{D_N} t_N)/2^{d_N}`
  and `b_N` even ⟺ `bit_{L_N+d_N}(ν) = 1` (GAP B's parity bit is the seed's
  first gap-window digit). Everything else this iteration filed leans on it:
  the F1/(T8) target repricing (kill ⟺ supp(ν) infinite; GAP B = the
  gap-window disjunct, the pincer's t_j ≠ 0 lead = the odd-run disjunct),
  the second proof of the door's sufficiency certificate, and the (T9)
  seed-cost census.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: a SIXTH
  independent code path written in this seat from the carrying pages'
  displays alone (`tmp/review/rv_sixth_path.py`; parity words from running
  the true shortcut map on odd integers, band side from PT's displayed
  recurrences only, deciding bit read off the integer's own binary digits —
  no DICT formula, no cylinder minima, no prior seat's code) printed
  `REVIEW SIXTH PATH PASS: 4975 states on 2498 integer-orbit gap-one
  prefixes (n odd < 20001); 1532 even-b events`, exit 0, both parities
  exercised; both mutations fire with concrete printed counterexamples
  (`parity_uncomplemented` breaks at n=9 N=1, `window_right` at n=43 N=1).
  RESOLVE's fresh hand fixture re-verified by my own arithmetic (word
  (1,2,1): b₁ = [1·2⁻³]₃ = 2 even with bit₄(25) = 1; b₂ = [17·2⁻⁵]₂₇ = 25
  odd), and RS2's three-coordinate criticality weld re-derived by hand
  (N_j < D_j·log₂3 ⟺ k_j/j > p* ⟺ j/N_j < 1 − 1/log₂3 — coefficients
  positive, constants match N3's page). The F1 fork logic re-walked: under
  the realizable reading supp(ν) finite forces s_N = 0 eventually, so b_N
  odd eventually — the "false pointwise on its own class" clause is
  correct. Verdict chain intact: ATTACK (3 drivers, 3 mutations), CONVERGE
  HELD ×4 with one honest downgrade ((T7)'s universal clause to prose
  judgment) + orbit-native fourth path (4 mutations), RESOLVE fifth path +
  full hand re-derivation (7/7 + 2/2 + 3/3 mutations re-fired), REVIEW
  sixth path. All rungs honest (candidate proof / computational evidence /
  proved-at-rung-of-inputs / prose judgment, tier 0 throughout); the bar
  verdict "GAP B open, ground gained" is exactly what the artifacts
  support.

### Addendum (fingerprint, same REVIEW session, after all writes)

Audited-state token: `4b53877f6690103d9da1d257b66bf0fd57fa653a`, computed
after the filings, corrections, memory fold, and post-mortem, with the
gate battery already run (it fails at `tools display-gate` on two
INHERITED displays in `corridor_family_dimension` — root's pen, radioed
as 5B5978D4; every gate this node owns is green: wiki lint, ledger
--check, reflint, route main.py, all seven util probes, my sixth-path
re-run). Exact command run from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
