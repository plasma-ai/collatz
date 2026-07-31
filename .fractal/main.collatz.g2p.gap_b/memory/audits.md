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

## 126.1

- **Model:** Claude Fable 5 (claude-fable-5), Claude Code REVIEW session
- **Timestamp:** Fri Jul 31 22:50:14 UTC 2026
- **Iteration label:** 126.1
- **Central claim audited:** the (T10)/BURST composite the iteration's filings
  and new frontier lean on — (T10)'s repetition price (plus lane in
  `U = 2(x+1)`: per-block affine law `U' = 3^d U/2^{d+g} + (2 − 2^{1−g})`;
  every block pattern P has odd-denominator fixed point `U*_P = M_P/Q_P`,
  `Q_P = 2^{N_P} − 3^{D_P}`; h consecutive applications of P force either a
  literal cycle or the pin `v₂(U_j Q_P − M_P) ≥ h·N_P`, hence
  `|U_j Q_P − M_P| ≥ 2^{hN_P}`), the MAC-r chain feeding it
  (`Y_i = (3X_i−1)/2 = 2^{2a_i−1}z_i`; `Y_{i+1} = 3^{a_i}z_i + 1`; REP's
  `8^h(z_{j+h}+1) = 9^h(z_j+1)` with `8^h | z_j+1`), the BURST integer core
  (`2^{3(h+1)} ≤ Y_j + 8 ≤ 2Y_j` at a=2 run starts), the twin escape branch
  (twin `M_P^- = −M_P`; at P=(2,1) the twin fixed point `U*^- = 8` IS the
  realized twin cycle's anchor `U^-(5) = 8`), and RESOLVE's +2 pin
  sharpening (`v₂ ≥ hN_P + 2` always).
- **Verdict: SURVIVED** — not refuted by this pass. Reason: a fresh code
  path written in this seat (`tmp/review/rv_audit.py`, mechanisms disjoint
  from all three records: block decomposition by literal parity runs,
  MAC-chain extraction by VALUATIONS alone with the r-count cross-checked
  against observed depth-1 anchor counts, pattern maps by exact Fraction
  affine composition, repeats found by scanning real orbit block words)
  printed `REVIEW AUDIT PASS: checks=4035154; pins=14540; min_pin_slack=2;
  mac_steps=459; max_a2_run_h=30`, exit 0. Every one of 14,540 literal-orbit
  pin instances satisfies the +2-sharpened pin with minimum slack EXACTLY 2
  (tightness now witnessed on literal orbits, not only RESOLVE's constructed
  instances); 459 valuation-extracted MAC-r steps exact (`v₂(Y)` odd,
  `v₃(Y_{i+1}−1) = a_i`, r-counts match); REP telescope/divisibility/size and
  the BURST core exact on a=2 runs to h = 30 (deeper than any prior record's
  stress: CONVERGE literal h=4, RESOLVE constructed h=24); the forcing
  lemma's exit arm confirmed structurally (every odd-q depth-2 anchor is
  terminal in its corner prefix — an assertion my first draft got wrong and
  the repaired form verifies); twin escape branch and plus-lane negative
  fixed point exact; my `drop_plus_one` mutation fires (v₂ = 2 ≪ 118 at
  x=3). One calibration note: my first run's failure was MY bug (asserting
  odd v₂ at exit anchors), not the chain's — the repair turned the exit arm
  into an extra confirmed check. The hand re-derivation of the pin transport
  (`U^{(k)}Q − M = 3^{kD}(U_jQ − M)/2^{kN}`, integrality at every realized
  anchor forcing `2^{kN} | U_jQ − M`) reproduced from the stated rule alone.
  Spot-check of RESOLUTION.md: `resolve_probe.py` re-run as recorded printed
  `RESOLVE PROBE PASS: checks=2362092; teeth=4/4`, exit 0, matching the
  record byte-for-byte on the final dict. All three records carry 126.1
  stamps with pinned models (CONVERGE claude-opus-5, RESOLVE
  claude-fable-5). The verdict chain — nine attack claims HELD (BURST's
  novelty honestly downgraded to corollary of gap_a's banked B2+D′
  mechanism), CONVERGE's three own products pressed by RESOLVE at their four
  named press-points, all done-conditions called MET — is exactly what the
  artifacts support; the bar verdict "GAP B open, clause 1 unmet, subclass
  kill + ground gained" is honest.

### Addendum (COMMIT seat, same run)

The fingerprint token was never computed at REVIEW: the seat ran the full
node battery to completion-or-bust before fingerprinting (per this ledger's
standing addendum rule) and the step boundary killed both the battery and
its watcher first — the same failure shape recorded once before on this
ledger. Recorded at COMMIT: (a) the tracked surface at commit time is
byte-identical to what REVIEW filed and audited — `git status` shows the
identical seven modified files and eleven untracked paths, and nothing ran
in between (the orphaned battery legs write only to scratch/temp; no
tracked file moved); (b) the battery's partial run covered the cheap gates
(tools ledger, three wiki roots' update+lint, ledger --check, reflint,
display-gate) plus a long prefix of the touched evidence legs — 1,305 log
lines, 163 leg/check pass markers, ZERO unexpected failures (every FAIL
line sits inside an expected-fail mutation-control leg marked ok); REVIEW
had separately run the route's own gate (`evidence/main.py` with the new
(T10) leg, exit 0) and all sixteen util probes green from their filed
homes; (c) the audited-state token computed at COMMIT over this unchanged
surface, with the exact recorded command run from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b`:
`e4e757be6fd8b8c3d35b0cddaf5c85f912575eaa`. No REVIEW-time token exists,
so the finish gate reads this review as stale BY RULE — no effect this
run: the completion requirements are unmet (GAP B open, not walled, no
stop order) and the node does not finish. For the next REVIEW: size the
battery-before-fingerprint sequence inside the step budget (start the
battery EARLY in the seat, or fingerprint after the route-local gates and
let COMMIT run the full battery), so the token lands in-session.
