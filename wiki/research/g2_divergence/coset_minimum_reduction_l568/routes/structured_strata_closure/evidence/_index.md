---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/structured_strata_closure/evidence
desc: |
  Exact stdlib probes, run by main.py: the exhaustive
  class/run/head quotient audit on all unit cosets at the three
  base rungs, the height-threshold verification, and the rung-local
  epsilon lemma's finite record with a mechanism-independent
  Stern-Brocot audit; beside them, standalone regenerate-on-demand
  batteries -- the (19,12) anchor/lemma/no-smooth spot checks and
  the coverage-diameter and head-attribution probe pair.  The
  threshold derivation and its audit sit in
  rung_local_epsilon_PROOF_AUDIT.md; the threshold comparisons run
  in util/height_threshold_check.py.
tags: []
sources: []
created: 2026-07-31T01:10:00Z
updated: 2026-10-07T22:33:07Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/structured_strata_closure/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/routes/structured_strata_closure/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/structured_strata_closure/evidence/main.py|main.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/structured_strata_closure/evidence/rung_local_epsilon_PROOF_AUDIT|rung_local_epsilon_PROOF_AUDIT]]: Tier-0 lead record auditing the E-5 rung-local epsilon: the four-line
threshold derivation for arbitrary odd D, D_prev >= 3 and the two
numerical thresholds the route names, against the pinned six-row table.

***

`main.py` runs the four probes under `util/` and exits 0 only if all
PASS.  Exact integers and Fractions throughout; no floating-point value
decides any verdict; machine tables land under `output/`.

- `util/strata_quotient.py` -- exhausts all six unit cosets at (5,3),
  (8,5), (19,12) (6,836 orbit states): for every smooth-cofactor odd
  head it verifies the exact lift equation, every no-wrap scaled pair,
  consecutive positions, the unique odd initial head, and the
  class-preserving first-wrap cofactor change; then the K1 injectivity,
  K2 reduced-height, and K3 exact-Fraction identities.
- `util/height_threshold_check.py` -- exact power comparisons showing
  the anchor-relative Zone-II radius clears the small-form and
  Evertse-Ferretti large-height thresholds (eps = 1/5, threshold
  max(D^{1/9}, 2^10)) at every recorded target spine cell (19,12)
  through (149,94).
- `util/rung_local_epsilon_sweep.py` -- the rung-local epsilon lemma's
  finite record by integer power comparisons only: enumerates the full
  intermediate-convergent (mediant) chain for log2(3) with K <= 20000
  (42 cells, 38 eligible consecutive pairs with D_{k-1} >= 3) and on
  every eligible pair gates rho_k >= beta_k + 1, both Evertse-Ferretti
  thresholds, the anchor-height coverage comparison, eps_k >= 1/3, the
  chain minimum exactly 561/1600 (rounding to 0.3506) at (569,359) ->
  (1054,665), the pinned transport spine's minimum exactly 1/3 at
  (8,5) -> (19,12), and the factorwise C(eps_k) < C(1/5) comparison;
  as a construction control the full chain has zero D_prev^4 < D
  failures while the convergent-only subsequence reproduces the three
  recorded failures.
- `util/rung_local_epsilon_independent_verify.py` -- a mechanism
  independent audit of the sweep: rebuilds the bounded chain by exact
  Stern-Brocot mediants from 1/1 < log2(3) < 2/1 sharing no code with
  the sweep, matches all 42 coordinates, and re-checks every eligible
  pair and the exact minimum against the sweep's table.
- [[research/g2_divergence/coset_minimum_reduction_l568/routes/structured_strata_closure/evidence/rung_local_epsilon_PROOF_AUDIT|rung_local_epsilon_PROOF_AUDIT]]
  -- the four-line
  threshold derivation for arbitrary odd D, D_prev >= 3, the pinned
  six-row table, the factorwise constant comparison on the finite
  record, and the quantifier audit separating the algebraic clearance
  from the finite-record epsilon floor.
- `util/spot_19_12.py` -- standalone exact spot battery at (19,12)
  (full dlog table, P = 1705): certifies the order, the anchor
  inventory (36/12/36/12 on the four cosets), the recorded Zone-II
  head zone distances {22, 27, 22, 22}, the anchor-origin lemma
  against every (head, anchor) pair (zero violations), the exhaustive
  beta <= 40 no-smooth-presentation result on all four heads, and the
  non-anchor-origin i = 1 witnesses.  Regenerate-on-demand; not run by
  main.py.
- `util/q2_probes/` -- the coverage/attribution probe pair (standalone,
  regenerate-on-demand, minutes to tens of minutes):
  `coverage_diameter_probe.py` (+ its independent
  `coverage_diameter_verify.py` and the byte-copied certified
  `quotient_engine.py`) computes the anchored-coset coverage profile
  and exact symmetric Cayley diameters 4, 5, 3 at (46,29), (65,41),
  (84,53) with the dlog-mutation and (19,12) controls;
  `attribution_probe.py` (+ `membership_engine.py`, a loader for the
  extreme_deep_finite_alphabet route's `util/deep_census.py`)
  attributes every recorded Zone-II bad head to a forward-anchor-empty
  coset and the three deep census roots to anchored cosets by
  exhaustive anchor-triple enumeration (its closing cross-check imports
  `probe` and `result.json` from a sibling `q2_probe_a/` directory that
  is not in the repository, so it cannot run to completion from the
  tree);
  `joint_diameter_149_94.py` computes the full (149,94) joint datum --
  certified quotient coordinates (2,2,2,8,30) of index 1920, exact
  diameter 5 with its distance histogram, loudness delta = 1/5 with a
  deafest character, the registered class distances ([11] at 3, [463]
  at 0, the multi-root class at 4), and the 32-class anchor count
  against the counting-law cap 36 -- by bounded local S-logs (orders
  at most 30, no full BSGS), with two-log/letter-label mutation
  controls and the sign-exact telescope check; its independent
  companion `joint_diameter_verify_149_94.py` reproduces every datum
  Smith-free by exhausting the 46,080-tuple local ambient product and
  quotienting by the certified orbit of 2.  Outputs are never
  committed.
