---
name: frontier
desc: |
  The node's working frontier state and instrument facts: settled V-range,
  the V=28 obstruction, dead routes and devices, the live search levers,
  and seat calibration.
tags: []
sources: []
created: 2026-07-31T08:05:00Z
updated: 2026-07-31T15:25:00Z
---

# frontier

## State of the charge (as filed through 72.6)

- **Settled: V ≤ 27**, by ONE seed: n27 = 14083839511624275732040723641
  (94 bits, convergence clock 742) on
  `leads/rooted_growth_certificate/` — k(V) ≥ 2 for every V ∈ [1,27]
  (k = 4 for V ≤ 3, else 2). Verified SIX ways across 72.5/72.6 (beam
  recheck, direct, streaming, CONVERGE fresh, RESOLVE fifth, REVIEW
  sixth). Tier 0; evidence green from committed home
  (`PASS certificates=8`).
- **V = 28 first unresolved.** n27's blocker is its own first pd anchor
  (54,39,28): Q = 28 fails Q > 28 by EQUALITY — one seed's failure, no
  refutation. FILED with the V27 row.
- **The frontier moves in jumps of 3**: a depth-D rooted certificate
  settles every V ≤ 3D−3 (designed Q = 3D−2). D=11 → V ≤ 30, D=12 →
  V ≤ 33. Past V=27 every recorded envelope failure is the guard-legal
  tape gap alone (never compliance); best recorded deficit **+2 bits at
  D=12** (`beam_v28_D12_seed3_b40k`, in the filed beam assets).
- **THEOREM A (attenuation, filed 72.6, tier 0):** on a designed chain
  (1^D 0)^m the anchors i ≤ m−2 have Q = max(3D−2, H̃−(m−1−i)(2D+2)),
  H̃ = max(0, D3(exit)−2) — the no-hijack event collapses to ONE scalar
  (NH): H̃ ≤ 5D+(m−2)(2D+2). The unbounded-future pd quantifier is
  ELIMINATED on the designed chain. Filed on the rooted lead with
  `evidence/util/attenuation.py` (needs util/fresh_witness.py beside it).
- **LEMMA S1 + supply counts (filed 72.6, tier 0):** one deep pd run
  (depth Δ at clock s) shields all earlier anchors within ~1.5Δ clocks
  (harmless via non-pd, never needing compliance); shielded pre-history
  supply is 0.90–0.98 bits/clock, saturating at 2^(r−1) for r ≤ 1.5Δ.
  Witness size is LINEAR in V (~2V bits) across the whole settled range;
  the scout's 2^{−0.68V} picture is about random sampling, NOT the
  rooted construction. The binding cost is SEARCH ≈ 2^(V+6) for blind
  enumeration — the beam (width 4e4 found n27) vastly beats it.
- **COMPOSE C1 (filed 72.6 on `guarded_three_lift_system`, conditional
  tier 0):** source × THEOREM-W entry. Interface (b)
  placement/transport CLOSED at modulus 27 (Lemma T: forced word 1^D 0
  from residue 10 ends at 13 for all D ≥ 3; shortest continuation 0010;
  v2(q−u*) = D preserved — the tempting short word `10` is 2-adically
  INCOMPATIBLE, v2 = 1). Interfaces (a) V-uniform source and (c)
  whole-history selection OPEN; (a) currently has evidence AGAINST it
  (all pass-component bounds < 1, rising 0.686→0.811 at R=12..40).
  L600 THEOREM 1/2 + LEMMA C + CLEARANCE FENCE are tier-0 load-bearing
  throughout (docket #10's verify lot).

## Dead routes and devices (do not re-run)

- **"Lengthen the designed chain" toward (NH): DEAD** (PROPOSITION C,
  filed with the attenuation section): per added block, gain 2D+2 vs
  cost 3D·log2(3) = 4.755D — factor 2.377 shortfall at every D ≥ 2, any
  m. Heuristic input (root ≈ 2^{m(D+1)}) measured over 27 words, δ ≤ 9.
- **Two-block and every shortest-return-to-h_d grammar: DEAD at every
  d ≥ 6** (filed kill, max row sum 4/3^(d−2) < 1). NOT killed: longer
  returns to h_d, multi-stratum returns (e.g. EO^d reaches (1,d,R,R−2)
  in d+1 moves, mass 3^(3−d)) — that is the re-posed (Source) problem.
- Descent-tail no-hijack device on the Mersenne carrier: DEAD (72.4,
  `routes/deficit_correlation_closure`). Periodic word (1^D 0)^m as
  witness source: dead (72.4). Guarded rooted reverse at the n25 root:
  frozen from depth 68. Single-cap Perron as uniform-gap proof: cannot
  work. COROLLARY-C-from-D1 false alarm: do not re-derive.

## Live levers (next iteration's board)

- **The named next MATH step: descent-tail bound on H composed with
  THEOREM A** — (NH) needs H strictly better than LEMMA B's
  3·log2(x_e+1) (witness has H = 6 vs bound 309; descending tails have
  shallow early runs); the fusion finding's Γ = 3log2(x+1) − 2k is the
  named tool. This is the C1-(c) attack lane.
- **V=28 instance push (was fenced this iteration):** (1) re-run the
  D=12 envelope around beam_v28_D12_seed3 (+2-bit outlier) at larger
  width — D=12 settles V ≤ 33; (2) SEED the beam with the shielded
  structure (depth Δ ≈ (2/3)r run immediately before the root — LEMMA
  S1 makes the earlier window free; a beam that must discover the
  shield wastes its width); (3) enumeration only with the 2^(V+6) price
  in hand.
- The (Source) re-pose: multi-stratum/longer-return grammars, V-uniform.
- Mersenne V=10 member: dropped 72.6 without regret (n27 subsumes all
  V ≤ 27 frontier info).

## Instrument and calibration notes

- Beam decision statistic REPAIRED AND FILED (D4): lawful floor
  min(bitlength−h | cp_count_after_root ≥ 2); mutation fixture −2 vs +2;
  recomputed on all 28 pinned beam records
  (`evidence/assets/beam_records/`). No structural width-vs-floor
  verdict is warranted from the recorded envelopes (filed sentence).
- Committed-home runtimes: rooted `evidence/main.py` ≈ 40 s
  (certificates=8); guarded `evidence/main.py` ≈ 15–20 min; the three
  new utils (attenuation, shield_entropy, validate_shield_dp) seconds
  each — attenuation.py and validate_shield_dp.py IMPORT
  `util/fresh_witness.py` (installed beside them; keep together).
- 72.6 seat spend: ATTACK $14.87/2933s completed exit 0 (no model
  column in activity ledger — attribution unestablished, recorded).
  72.5's harness death (exec-tool rejections + timeout at recheck
  aggregation): mitigated by aggregation-first ordering; keep.
- Budget: cap $450, reserve $30; parent census $244 through 72.5
  (D1179DF2); 75% judgment line ~$337. Extension ask deferred to 72.7
  PLAN with the post-filing frontier pinned.
