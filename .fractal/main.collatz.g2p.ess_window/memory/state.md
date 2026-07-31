---
name: state
desc: |
  The node's standing state: docket status per audit item, the key
  structural findings the corpus filings carry, operational
  calibration (seat costs, probe cost shapes), and what the next
  iteration owes.
tags: []
sources: []
created: 2026-07-31T06:24:35Z
updated: 2026-07-31T06:24:35Z
---

# state

## Docket status (after iteration 1's filings)

All four owned items carry filed product on the route's ladder
(`math/spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/`),
tier 0 throughout:

- **Item 1 (probe extension)**: FILED — `evidence/extended_probe/`
  (b = 0 and 1 ≤ b ≤ 32 exhausted to K ≤ 200000; full joint window to a
  declared 120M-point boundary through K = 4961; least-chain-head
  dedup, per-sign splits; census scope facts S1/S2 declared), plus
  `evidence/powered_kill_test/` (the scale-relative leg with actual
  detection power — worst excess 5.89 bits vs 16.45 alarm). No route
  kill: no recurring small value past K ≤ 12, all at tiny conductors.
- **Item 2 (degenerate-tree lemma)**: FILED — `degenerate_tree_lemma.md`
  mint-ready + `evidence/degenerate_tree/` (10/10 pair closures,
  rank 6, injection, A(4,6) = exp(24^12·7), 8BS count, prefix
  g(B,S) = max{7, 2G(max{B,S})}); companion
  `conductor_monotonicity_lemma.md` + leg (D′ < D on the whole spine,
  649 exact certificates + analytic tail) repairing the route's FALSE
  |s| ≤ B+2^c bound to S = B(1+2^c).
- **Item 3 (kill battery)**: FILED — `kill_battery_and_effectivity.md`
  + route-page clauses (realizer pass for the abstract family; creature
  and L34 conditional on the inventory, stated as such; twin vacuous;
  L260/L261 priced by totality, L321 by the all-orbit conclusion).
- **Item 5 (effectivity audit)**: WALLED, honestly — no cited row maps
  H2's pd events to initial-anchor (E)-events; the FLOOR path (L683 +
  L325(e)) consumes divergence at TWO proof sites (L325(e)'s
  distinct-value step re-invokes it via L325(a)); brick = the
  orbit-level inventory theorem (uniform B(V), c(V), sign, index,
  lift, anchor, 2/3-side carry), prose judgment, reopening condition
  stated on the route page.

## Key structural findings (filed on the route page; the short forms)

1. **The anchor barrier (the iteration's lead finding, radioed
   A085B29F p7 by CONVERGE)**: the ESS mechanism reaches
   initial-anchor windows ONLY. At translated windows (t_0 unbounded)
   the coefficient set is infinite (no ESS total exists) AND the
   conclusion itself is false (unbounded-anchor minimum representative
   stays ≤ 13 while bits(D) grows 3 → 41; ⟨2⟩ has index ≤ 112 in
   (Z/D)^* out to 76-bit conductors). The whole route now reduces to a
   door-side read the owning front holds: does L568's pinned family sit
   at the initial anchor? Translated ⇒ route dead.
2. **The sign price**: c-cancellation holds at (E)'s normalization, so
   the route can NEVER supply the sign itself — sign-consumption must
   come from the item-5 inventory.
3. **Two false statements were live on the tracked route page and are
   now repaired**: the |s| ≤ B+2^c implication (exact counterexample at
   (5,3)→(8,5), s = −7) and the "every 2-element vanishing subsum
   closes by valuations alone" sentence (M1+M3 is realizable at every
   rung; closure needs the complementary triple).

## Operational calibration

- ATTACK seat 1 aborted (exit 143, unpriced, ~3203s in); the retry seat
  completed at $23.80 / 3594s and produced the whole product. Detached
  seats can die mid-run; the retry mechanism worked.
- Probe cost shape: extended probe ~610s; full joint (b,t) window is
  Θ((log D)²)/rung — infeasible past K ≈ 5000 (next rung alone = 50M
  points); BSGS anchor decision infeasible past K = 29 (√D ≈ 7.6·10^8).
  Pohlig–Hellman with D factored is the next tool if the barrier range
  needs extending.
- Mutation-teeth law learned: fixture-equality guards are tamper
  detectors, NOT content teeth — CONVERGE proved the original
  monotonicity leg CERTIFIED two mathematically fatal code-constant
  corruptions (720→72, 120→12). RESOLVE's repair pattern: pin the
  citation constants once, derive everything at run time, add code
  content teeth mutating a scratch copy. Both filed audits now separate
  the two kinds honestly.
- Iteration 1 total burn ≈ $73 of the $250 cap (PLAN ~$4.3 + ATTACK
  ~$24 incl. abort + CONVERGE/RESOLVE/REVIEW) — well under the
  ≈$250/iteration commissioning estimate.

## What iteration 2 owes (unless the parent redirects)

Completion requirement 3: radio the per-item verdict summary to
`main.collatz.g2p` (one line per item, filed/walled, priority 6), then
`node finish`. All four items are filed; iteration 2 is wind-down.
Optional cheap hardening if the docket reopens: extend the
anchor-barrier decision past K = 29; extend the powered kill test to
the joint (b,t) window.

## Promotion candidates (staged for the parent/verify channel; flag, never fire)

1. `degenerate_tree_lemma.md` — mint-ready claim-grade statement;
   consumes L328 (t1) + L611 (t0); needs a captain id block and a
   fresh-context verify pass. Mature.
2. `conductor_monotonicity_lemma.md` — computer-assisted candidate;
   same channel; the promoter owes a folklore/source check (routine
   consequence of any effective irrationality measure).
3. The anchor barrier's mechanism half (unconditional, elementary) —
   could graduate to its own claim if the owning front wants it citable
   from the door program; currently a route-page scope bar.
