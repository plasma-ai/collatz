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
ledger.

## 126.2

- **Model:** Claude Fable 5 (claude-fable-5), Claude Code REVIEW session
- **Timestamp:** Sat Aug 1 01:17:24 UTC 2026
- **Iteration label:** 126.2
- **Central claim audited:** the (T14) composite the iteration's filings lean
  on — (T14-LAW) the all-odd tree's forced-shift closed form
  `u_j ≡ −3^{−(D_j+d)}(3^d X_j + 3^d − 2^d) mod 2^{d+1}` with its sixteen
  live-cell table, (T14-DEAD) the three dead cells, the frozen-row
  tautology/wall (C1's window law `W_j = 2^ℓ − 1 − u_j` under the `n_j ≥ 1`
  hypothesis + C2's exact wall for the growing D-residue pin), (T14-DEF)'s
  deficit-reset corroboration, and (T14-CRE)'s creature geometry (`p*` is the
  exact supremum of plus-lane gap-one creature densities, via banked L268(a)
  tier 1; the C8 creature is low-lift but NOT gap-one, block density
  8/9 > p*, subcritical exactly by `2^26 < 3^17 < 2^27`).
- **Verdict: SURVIVED** — not refuted by this pass. Reason: a FOURTH
  mechanism written in this seat (`tmp/review/rv14_audit.py`: all-odd tree
  discovered by pure orbit-parity simulation over every refinement candidate,
  transport `X' = X + 3^D u` spot-verified by 788 full orbit runs; no carry,
  no Γ, no closed form in the discovery loop) printed
  `REVIEW T14 AUDIT PASS: checks=118257 edges=21982 width@120=241
  maxD2@120=64 live_cells=16/16 dead_hits=10751 orbit_verifs=788
  frozen=[4, 3, 2] b61: k2=43 c=162bits x0=168bits`, exit 0. Every one of
  21,982 tree edges (equal to RESOLVE's transition count on an independent
  build) matches (L)'s closed form and the staged table verbatim; all 16 live
  cells observed live; 10,751 dead-cell candidates all carry s = 1; the
  frozen tautology, deficit-reset law, and window law hold at every edge; the
  census cross-check (width 241, max depth-2 count 64 at 120 blocks)
  reproduces (T9) exactly; the literal seeds' strict terminal frozen counts
  [4,3,2] reproduce with (L) checked against raw seed digits per block; the
  [1]^∞ and [2]^∞ fixtures come out exactly (s = 0 at block 0 then s = 1
  forever on [2]^∞ — R3's "N ≥ 1" scope confirmed); C8's word is realized as
  a positive cycle at c = 2^27 − 3^17 = 5077565 by literal T_c orbit closure
  (L268(a) consumed at its live tier-1 row, statement re-read this session);
  a FRESH gap-one plus-lane creature witness at b = 61 blocks — beyond the
  staged 1..60 sample — closes its literal cycle at k2 = 43 (density
  43/61 < p*, maximality confirmed: k2 = 44 would be supercritical); the twin
  {5,7,10} sits at density 1 > p* with d(W) < 0 matching c < 0; and my
  mutation tooth fires (deposit deleted ⟹ the u = 0 slice moves from odd
  admissible anchors to even anchors only). Before the machine run, the whole
  sixteen-cell table was re-derived BY HAND at this seat from (L): the four
  congruence forms are u ≡ 1−X (d=1, D even) and X−1 (d=1, D odd) mod 4,
  u ≡ 3−X (d=2, D even) and 1−3X (d=2, D odd) mod 8 — every live entry and
  every dead entry matches. Two calibration notes: (a) my first run failed on
  MY root convention (n_0 = 1, the (T9)/(ALL-ODD-n) convention) against the
  drafts' n_0 = 0 — under n_0 = 1 the borrow form holds at j = 0 too, which
  CONFIRMS that the true hypothesis on the window law is `n_j ≥ 1` exactly as
  the P2 filing instruction states it; the break was mine, not the chain's.
  (b) My first live-cell count (13) was my own arithmetic error (16 is
  correct: 3+3+3+2+1+3+1). The three records agree with each other and with
  this pass; every rung honest (candidate proof / computational evidence /
  proved-for-finite-exact-computations / heuristic, tier 0 throughout except
  where banked rows are cited at their live tiers); the chain's own verdicts
  — Leg 1 MET, Leg 2 outcome (c) exact wall, Leg 3 MET at scoped level, GAP B
  OPEN, lane NOT walled, no breakthrough — are exactly what the artifacts
  support.

### Addendum (COMMIT seat, same run)

The fingerprint token was never computed at REVIEW: the seat started the
full node battery EARLY (per this ledger's standing addendum rule) and the
step boundary still killed both the battery and its watcher mid-run — the
THIRD occurrence of this failure shape on this ledger; the 75-leg
branch-wide evidence sweep does not fit any single seat's budget beside a
filing-heavy review. Recorded at COMMIT: (a) the tracked surface at commit
time is byte-identical to what REVIEW filed and audited — `git status`
shows the identical five modified files and five untracked paths, and no
tracked file moved after REVIEW's last write (the orphaned battery legs
write scratch and self-regenerating probe outputs only; none shows as
modified); (b) the battery's partial run covered every cheap gate green —
tools ledger, wiki update+lint on all three roots, ledger --check, reflint,
display-gate (offending 0 after REVIEW's six truncation-marker repairs) —
plus 24 of 75 branch-touched evidence legs, 293 pass markers, ZERO
unexpected failures; REVIEW had separately run the route's own gates green
(all four new (T14) probes from their filed homes, memory lint, node
lint.sh); (c) the audited-state token computed at COMMIT over this
unchanged surface, with the exact recorded command run from the worktree
root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b`:
`79a849280e4889c576020b87939d4fecdfb8fc7c`. No REVIEW-time token exists, so
the finish gate reads this review as stale BY RULE — no effect this run:
the completion requirements are unmet (GAP B open, not walled, no stop
order) and the node does not finish. Standing note for the next REVIEW,
sharpened by three occurrences: fingerprint after the route-local gates
(display-gate + own probes + lint) and let COMMIT own the full battery —
the battery-to-completion-then-fingerprint sequence has now failed the
step budget every time it was attempted. Recorded at COMMIT: (a) the tracked surface at commit time is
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

## 126.3

- **Model:** Claude Fable 5 (claude-fable-5), Claude Code REVIEW session
- **Timestamp:** Sat Aug 1 05:19:28 UTC 2026
- **Iteration label:** 126.3
- **Central claim audited:** the (T15) composite this iteration's filings lean
  on — (i) the López–Stoll Theorem 1 proof is REFUTED as written (the
  parity/completion bridge: source:156's "a word whose real Φ-sum lands in
  Q_odd is that number's parity vector", source:278–282's reading of the
  diagonal inverse limit as the real number's 2-adic expansion, and the same
  step at source:957 inside Lemma `infinito`; displayed Result 1 at
  source:480–486 is FALSE, not merely unsupported); (ii) (T15-BAR) — witnesses
  INSIDE the gap-one low-lift class at block density p ≥ 21/22 > p*: aperiodic
  words with Φ_R(v) = −y₀ realizing dense Q_odd and Q∖Q_odd values whose
  genuine T-orbits are finite; (iii) (T15-REACH) — for every t ≥ 2 the
  threshold-t family is strictly supercritical with envelope
  liminf p ≥ p_lo(t) > p*, limsup p ≤ p_hi(t), both → p*: the archimedean
  barrier bites at every supercritical density.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: (1) the cited
  source lines were read at this seat directly from the independently
  hash-matched `The3xinR.tex` (sha256 6a60a8e6…cf49, RESOLVE's independent
  fetch byte-identical) and say exactly what the records claim — both bridges
  are unsupported as written and Result 1 is displayed as quoted. (2) A FOURTH
  mechanism-disjoint code path written in this seat
  (`tmp/review/rv15_audit.py`: Φ_R by the DIRECT SERIES over one-positions —
  no φ recursion, no telescoping-only path; genuine orbits replayed by
  numerator parity; REACH displays re-checked as exact rational inequalities
  at every B-index) printed `REVIEW T15 AUDIT PASS: all checks green`, exit 0:
  the paper-convention anchor (−65/27), both high-density fixtures (Φ_R →
  −3/2 ∈ Q∖Q_odd and −4/3 ∈ Q_odd with prescribed b₀=1 vs actual parity 0),
  all seven in-class witnesses (five Q_odd + two dyadic; exact telescoping at
  every one of ~1,187 letters each; min interior A-run 21; block density ≥
  193/200; v₂ entry then strict descent; genuine T-orbits all finite), the
  exact integer certificates (3·9²⁰ < 32·8²⁰ ≤ 3·9²¹; 3⁴³ > 2⁶⁵), the band
  lemma and both LOWER/UPPER displays exact at every B-index at t ∈ {9/2, 25}
  (374 and 730 B's), and p_lo(t) > p* at 60-digit precision. My two teeth fire
  (deposit deleted → escape at block 3; t = 3/2 → escape at block 14). (3) One
  calibration note: my first run's 7 failures were MY indexing bug (stride-3
  block sampling on mixed-length blocks) — the break was mine, not the
  chain's. (4) One REAL statement defect found and repaired at filing: two
  staged texts claim the pseudo-orbit is bounded "in [5, 5+(9/8)t]" — that
  interval holds for BLOCK-start states only; letter-level states exceed it
  (max ≈ 14.48… at t = 2 against 29/4 = 7.25) while staying bounded by
  (9t+40)/4, and the accumulation-point consequence survives via the block
  subsequence. Filed with the corrected wording; CONVERGE §2.3's statement
  carries the same defect (noted here, superseded by the filed text). All
  rungs honest (candidate proof / computational evidence, tier 0 throughout);
  the chain's own verdicts — C1–C5 HELD, leg done-conditions MET,
  REFUTED-proof-not-theorem, GAP B open, no bar movement, ground gained — are
  exactly what the artifacts support.

### Addendum (fingerprint, same REVIEW session, after all writes)

Audited-state token: `f020d4f0130f1d488ce30016b29dcfea47c476a1`, computed
after the (T15) filings, the two probe placements, the memory fold, and the
post-mortem, with the route-local gates run green in this seat (wiki lint
math, tools ledger --check, reflint, display-gate offending 0, route
main.py, both (T15) probes from filed homes plus one fired tooth each,
memory lint) — the full node battery is COMMIT's, per this ledger's
standing rule. Exact command run from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 162.1

- **Model:** Claude Fable 5 (claude-fable-5), Claude Code REVIEW session
- **Timestamp:** Sat Aug 1 08:27:22 UTC 2026
- **Iteration label:** 162.1
- **Central claim audited:** the (T16) salvage composite this drain iteration
  files — (16.1) the deposit ledger on the gap-one class (tier-0 scope
  extension of I.1 from depths {2,3} to {1,2}), the exact threshold weld
  λ(1+p*) = 1 with proved critical-shell witnesses on both sides (zero
  slack), the depth-1 A1 repair (16.9)/(16.10), the Φ/support equivalences
  (16.11)–(16.13), the raw-column bit dictionary and forecast site
  (16.16)–(16.20) (GAP B ⟺ gap-site nonstabilization of one displayed
  recursion — named OPEN, not claimed), the margin-account coordinate map
  (16.21)/(16.22), and the transferred depth-2 window subclass kill (16.23)
  — all at candidate-proof/tier-0 rungs, salvaged from the dead
  predecessor's attack under fresh 162.1 verification; plus the chain's
  salvage verdicts (C1–C5 HELD; D1: independent-discriminant count 8 → 5;
  D2: the run_mutations.py manifest row is destructive as written, refined
  by RESOLVE F1 to a rename filing).
- **Verdict: SURVIVED** — not refuted by this pass. Reason: a FOURTH
  mechanism-disjoint code path written in this seat
  (`tmp/review/rv16_audit.py`: parity words from RUNNING THE TRUE SHORTCUT
  MAP on literal positive odd integers; R_t as the integer's own residues
  n mod 2^t; deciding bits read off n's own binary digits; no cylinder
  lifting, no constructed fixtures, ledger side by modular inverses only)
  printed `[162.1-review] REVIEW T16 LITERAL-ORBIT AUDIT PASS: words=393
  checks=21192 max_blocks=24 depths={1: 1223, 2: 584} red_fixture=n1`,
  exit 0: on every one of 393 literal odd integers n < 20001 with a ≥4-block
  gap-one prefix (up to 24 blocks), the (16.1) ledger congruence reproduces
  n mod 2^{N_J} exactly; the closed form y_t = 3^{O_t}(R_t+Σ_t)/2^t is
  integral, equals the (16.19) forecast recursion at every tape time, and
  satisfies A1's range with (16.9)/(16.10) at every block end; the
  (16.16)/(16.19) bit dictionary b_t = bit_t(n) holds at every index; the
  (16.4) telescope is exact; and both of my mutation teeth fire
  (shift_deposit breaks the congruence, flip_letter breaks the dictionary).
  The n = 1 red fixture appears literally (all-depth-1, gap-one forever) —
  the unqualified equivalence is false exactly as the section states. D1
  re-confirmed by direct source read at this seat (independent_check.py:186
  `word[0] == 1` identically true on gap-one words; v_ledger_check.py:132–134
  `got != expected + 1` one line after `assert got == expected` —
  tautologies): 5 genuine discriminants, not 8. CONVERGE's own from-statements
  checker and RESOLVE's small-N margin-map path both reproduced upstream
  (printed outputs read in their records; RESOLVE re-executed the teeth
  audit). All rungs honest (candidate proof / computational evidence, tier 0
  throughout; banked rows cited at live tiers — L260(T3) read live at
  tier 2); the chain's own verdicts — C1–C5 HELD at rungs, bar clause 1
  OPEN, clauses 2–5 discharged at instrument scope with D1's count
  corrected, GAP B open, lane NOT walled, terminal under the sponsor's
  wind-down order 2E4E09B6 — are exactly what the artifacts support.

### Addendum (fingerprint, same REVIEW session, after all writes)

Audited-state token: `ff2f6b379c965d4209917a2eb9f909987c90cf9a`, computed
after the (T16)/handoff/pool8 filings, the evidence tree placement (probe
trio + verify quartet at three-seat-verified bytes; the D2/F1 rename
executed), Correction 4's tracked-registry repair, the memory fold (estate
map, terminal frontier, this ledger), and the post-mortem, with the
route-local gates run green in this seat (wiki lint math clean after four
dangle/link-row repairs; tools ledger --check; reflint; display-gate
offending 0; route main.py; all six T16 drivers green from their filed
homes; the tracked 14-tooth battery green post-repair; memory lint clean)
— the full node battery is COMMIT's, per this ledger's standing rule.
Exact command run from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 162.2

- **Model:** Claude Fable 5 (claude-fable-5), Claude Code REVIEW session
- **Timestamp:** Sat Aug 1 10:46:52 UTC 2026
- **Iteration label:** 162.2
- **Central claim audited:** the closeout composite this drain iteration's
  finish decision rests on — the 162.1-filed terminal estate stands
  unchanged post-merge (route page, door page, memory estate map
  byte-frozen; terminal handoff complete with clause 1 OPEN and clauses
  2–5 at instrument scope; parent residue 9EC5F6EC fully consumed; the
  withdrawn pool9 C4 cylinder counterexample consumed nowhere), and the
  FULL official node battery is complete green this iteration (84/84
  touched evidence legs), with the tracked side effects exactly the five
  known entries (two tschakaloff `elapsed_seconds` diffs, the keyhole
  F1 pair, the plan file).
- **Verdict: SURVIVED** — not refuted by this pass. Reason: (1) my own
  fresh run of the route gate
  (`routes/gap_b_parity_bit_event/evidence/main.py`, printed output read,
  log at `tmp/review/closeout_162_2/rv_route_gate.log`) printed
  `GAP B PARITY BIT EVENT GATE PASS` with all four RED mutation teeth
  fired, `(T10) REPETITION PASS: checks=58095; mutations=5`, and the
  (T1)–(T5) ledgers matching the filed statements; exit 0 confirmed
  separately. (2) Both battery records read first-hand at this seat:
  `battery.exit` = 0 twice (ATTACK 09:00:07–09:32:24; CONVERGE's
  independent detached re-run 09:54:25–10:26:14), each log's last stamped
  line is the single `gate battery: all green` marker, and my own
  `grep -c` counts 84 leg headers in each log against my own 84-leg
  touched-set derivation from test.sh's rule (merge base `40822e1a1293`) —
  under `set -euo pipefail` marker+exit-0 proves all 84 legs exited 0
  (the structural argument in CONVERGENCE.md C1.3, re-read and correct).
  (3) RESOLUTION.md spot-checked per protocol: its L583 ruling
  re-verified by my own read of the battery2 log — the leg launched
  09:56:26, entirely after the parent's confessed 09:49:30Z stray
  SIGTERM (inbox 2522/AA77C39A), and printed its `[PASS]` lines — so the
  parent's re-run directive is discharged on fresh output, and coverage
  closes at 84/84 green twice on byte-identical leg files (RESOLVE's own
  84/84 hash pass). (4) The chain's one downgrade (C8: ATTACK's
  side-effect completeness — the live auditor returns FAIL on the
  five-entry surface its own battery produced, CONVERGE's differential
  trace) and the two tooling findings (F1: the L690 leg writes
  `mutation_results.json` into the L315 keyhole lead's tracked evidence
  dir, parent-ruled delete path in 2526/78741421; F2: `touched()` leg
  ORDER is locale-dependent, coverage must compare sets) are all
  verified readings of artifacts I inspected, not hearsay. All three
  records carry the current stamp; CONVERGE/RESOLVE model stamps match
  their step pins (opus-5/fable-5); ATTACK's served model is unrecorded
  (no node pin exists — an activity-surface fact, recorded upstream, not
  imputable either way). No mathematical claim moved: GAP B stays OPEN,
  the lane RETIRED under order 2E4E09B6, not walled — exactly what the
  artifacts support.

- **Calibration notes folded here (plan §orientation + RESOLVE §8):**
  (a) the PREPARE brief's inbox snapshot was stale (listed seven read
  messages as unread; the wind-down ACK 3238948E already existed) —
  harmless this run, one recurrence-watch line, not canon revision;
  (b) the full serial battery is ~1,909–1,937 s wall on this box — it
  FITS a 2h seat comfortably; the three prior step-boundary kills were
  seats that started it late or beside heavy filing, and the fourth kill
  (CONVERGE attempt 1) was the parent's stray pgrep sweep (2522), NOT
  process-group reaping — do not fold CONVERGE's group-reaping lesson as
  attempt 1's proven cause; (c) F2 means any future coverage predicate
  compares leg SETS, never sequences.

- **Precision note recorded after the gates ran:** CONVERGENCE.md's fourth
  F1 confirmation — the display-gate `files swept` count incrementing
  5432 → 5433, attributed to the battery-written `mutation_results.json` —
  does NOT survive the delete: this seat's post-deletion display-gate run
  still sweeps 5433 files (offending 0, gate green). The count delta's
  cause is unattributed; F1 itself is unaffected — it stands on the code
  read at both line sites, the differential `wiki update` output, and the
  direct file trace. Do not cite the display-gate count as F1 evidence.

### Addendum (fingerprint, same REVIEW session, after all writes)

Audited-state token: `cd04ff3bd4113df32876a130d533a18b605b739d`, computed
after the filings (the route-page timeless repair applied from ATTACK's
staged patch; the parent's 2526 ruling executed — keyhole
`mutation_results.json` deleted with an evidence copy at
`tmp/review/closeout_162_2/`, keyhole `evidence/_index.md` restored to
HEAD bytes, `wiki update --path math` confirming "Nothing to update.",
keyhole path clean in `git status`), the memory fold (audits entry,
state.md gate-battery facts), and the post-mortem, with the route-local
gates run green in this seat (tools ledger --check; reflint;
display-gate offending 0; wiki lint math clean; memory lint clean; node
lint.sh clean; route `evidence/main.py` re-run fresh by this seat, exit
0, `GAP B PARITY BIT EVENT GATE PASS`) — the full node battery is
COMMIT's per this ledger's standing rule, and it is ALREADY complete
green twice this iteration (ATTACK 09:00:07–09:32:24 exit 0; CONVERGE's
independent re-run 09:54:25–10:26:14 exit 0), so COMMIT's cheap-gates
branch applies. The two tschakaloff `elapsed_seconds` diffs remain in
the tree deliberately (the plan's battery-regenerator carve-out; COMMIT
commits them) and are inside this token. Exact command run from the
worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 162.3

- **Model:** Claude Fable 5 (claude-fable-5), Claude Code REVIEW session
- **Timestamp:** Sat Aug 1 13:03:31 UTC 2026
- **Iteration label:** 162.3
- **Central claim audited:** the closeout composite this iteration's finish
  decision rests on — a FRESH official node battery at post-merge HEAD
  `e72c13a5` is complete green (exit 0, single terminal `gate battery: all
  green` marker as the last line, 84 leg headers equal AS SETS to the
  touched set derived from test.sh's own rule, the L651 leg's NEW post-merge
  bytes proven executed by the printed 140-certificate, the L583 leg fresh
  green discharging both parent kill notices), the terminal estate is intact
  across the merge (route page, door page, memory/state.md byte-identical
  pre-merge/HEAD/worktree; the regenerated routes index the only adjacent
  delta; live status exactly the five known entries), and the branch
  decision is GREEN/finish conditional only on COMMIT's post-REVIEW gates.
- **Verdict: SURVIVED** — not refuted by this pass. Reason: a FOURTH
  mechanism written in this seat (`tmp/review/closeout_162_3/
  rv_closeout_audit.py`: per-leg BLOCK parsing keyed by header path — not
  regex sweeps — with my own git-subprocess touched-set derivation,
  block-scoped provenance and red-scan classification) printed
  `REVIEW CLOSEOUT AUDIT PASS: fresh record certifies current tree; stale
  record rejected`, exit 0 — 14/14 checks green, and MY tooth fires: fed
  the 162.2 predecessor log, my checker rejects it on exactly the L651
  provenance checks (both the missing 140-line and the present stale
  139-line) while its coverage stays perfect — the precise staleness risk
  this iteration existed to close. Two REAL evidence legs re-run fresh in
  this seat, printed output read: L651 printed `PASS: 5/5 L651 checks
  green` with the live `278^140 <= 2*277^140` certificate (exit 0), and
  the route gate printed `GAP B PARITY BIT EVENT GATE PASS` with all four
  RED teeth fired and `(T10) REPETITION PASS: checks=58095; mutations=5`
  (exit 0). Blob identity of the three stable surfaces re-derived by my
  own `git rev-parse`/`hash-object` (all `0cf0c9db`/`45253e83`/`c87f05ad`
  across pre-merge/HEAD/worktree); the tschakaloff diffs re-read by my own
  `git diff` — exactly two `elapsed_seconds` pairs, nothing else. HEAD
  unmoved since the battery ran. The chain's own verdicts — ATTACK's five
  claims all HELD at Computational evidence (CONVERGE, with one honest
  scope downgrade: the pool9 search covers two FILES, not two trees, and
  the one wider hit at memory/audits.md:441 is a record of
  non-consumption, not a consumption), RESOLVE's coverage ledger COMPLETE
  and branch decision GREEN — are exactly what the artifacts support. The
  two substantive chain products beyond confirmation both verified as
  readings this seat consumed: CONVERGE §14's correction of the plan's
  composition note ((16.20) ≡ NSP is OVERSTATED — quantifier domains and
  anchoring invariants differ, no proved bridge, and the gap-site
  restriction is NOT transportable because the sitewise reading is refuted
  on the NSP page's own census) and §3.1's tier-drift audit (three cited
  rows moved UP across the merge, none down, no over-tier citation on the
  route page — no repair needed). No mathematical claim moved: GAP B stays
  OPEN, the lane RETIRED under order 2E4E09B6, not walled.

- **Calibration notes folded here (plan §continuation):** (a) the PREPARE
  brief's gate guidance ("cheap-gates branch applies") missed that the
  parent merge changed the BYTES of one in-set battery leg (L651) — caught
  at PLAN by this thread's own diff walk; second brief-quality watch line
  (the first was the stale inbox snapshot), different failure type,
  recurrence-watch, not canon revision. (b) Battery timing reconfirmed:
  1,925 s serial nice'd at 84 legs — fits one seat with ~90 min margin when
  launched as the seat's first act; durable copy of both lessons in
  state.md's gate-battery facts. (c) The plan's "log lines carry timestamp
  prefixes" note was false of this run's log (wrapper-dependent format);
  durable parser lesson also in state.md.

### Addendum (fingerprint, same REVIEW session, after all writes)

Audited-state token: `5bb686209d8d518a849b116e3730af17b1a4f6b7`, computed
after all of this session's writes (the F1 delete path executed per ruling
2526/78741421 — keyhole `mutation_results.json` evidence-copied to
`tmp/review/closeout_162_3/` and deleted, keyhole `evidence/_index.md`
restored to HEAD bytes, `wiki update --path math` printed "Nothing to
update.", keyhole path 0 status entries; the memory fold — this entry, its
calibration notes, state.md's two new gate-battery lessons; the post-mortem
on the 162.3 plan), with the route-local gates run green in this seat
(tools ledger --check; reflint; display-gate files swept 5434, offending 0;
wiki lint math "No issues found"; memory lint clean; node lint.sh clean;
plus this seat's own fresh evidence re-runs: L651 5/5 green, route gate
`GAP B PARITY BIT EVENT GATE PASS` with all four RED teeth fired) — the
full battery is this iteration's ATTACK record (green, 84/84, exit 0, at
this same HEAD e72c13a5), per this ledger's standing rule that COMMIT owns
battery-vs-fingerprint sequencing. The tracked surface inside this token is
exactly the two tschakaloff `elapsed_seconds`-only JSON diffs (the plan's
battery-regenerator carve-out; COMMIT commits them); zero untracked project
files remain. Exact command run from the worktree root with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b`:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.gap_b/.fractal/main.collatz.g2p.gap_b/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
