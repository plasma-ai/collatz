---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence
title: "Exact evidence for controlled pole excursions"
desc: "Replay the finite carry certificate, guarded identities, ordinary counterfamilies and selected-cut first tests."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:38:53Z
---

# Exact evidence for controlled pole excursions

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/main.py|main.py]]: ...

***

This is author evidence for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|original-source excursion sketch]]
and its linked claims. It supplies no independent tier and no solution of L528.

From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/main.py
~~~

The default is the complete check, with no reduced mode. It takes a few seconds
on a typical workstation, uses integer and rational arithmetic and the shared
`tools.Checker`, and exits nonzero on any failed obligation, including under
`python -O`. It writes no products. Dependencies are the repository environment
and the three retained input files below, resolved relative to the entry point.

## Required inputs and checked clauses

- `assets/carry_cover.json` is the complete 1024-residue contraction table.
  Each row specifies its two literal words and exact carry coefficients.
  The checker verifies domain and uniqueness, recomputes the coefficients,
  checks the full coefficient paths and ordinary positive realizers, and then
  replays the policy on every integer in the 2231-state invariant core. Both
  escape words are exposed in the code and proof. The table was constructed
  by the ascending finite word procedure stated in L4604; no discovery search
  or cached hitting summary is required for verification.
- `assets/ordinary_pairs.json` contains seven exact original positive pairs
  for $r=2,6,13,54,100,270,430$, with their anchor times and return lengths.
  Each input is the prescribed word residue plus 37 times its binary modulus.
  The checker reconstructs the canonical closed word, verifies that exact
  source formula, replays both actual orbits, and checks every original-prefix
  payment. It determines global depth envelopes by the rigorous ordinary
  height cutoff. The selective-anchor census checks all eligible times in
  the stated finite return interval. These are finite witnesses, not an
  infinite recurrent source.
- `assets/isolated_resets.json` holds eleven ordinary finite paired histories
  meeting a pole at an isolated endpoint. It retains original values, both
  literal words, initial phase and final slope. The checker verifies their
  endpoint relations, exact positive-bank product and rational charge. These
  examples demonstrate charged nonidentity resets; they prove no cofinal
  occurrence claim.

The entry point also checks the eleven specified finite graph edges and 61
coefficient states, the integer inequalities used in the reciprocal
estimate and ordinary cutoff, the six three-state gap optimizers including
isolated zero gaps, and one deterministically constructed padded ordinary
pair with 3763 paid literal steps and four globally certified shallow pd cuts.
For the six principal graph edges it computes the nonzero residuals under
$3x-1$ and $5x+1$ with the maps held fixed.

## What execution does not prove

The 1024-residue cover and 2231-state replay form the finite certificate in
L4604. Its reduction from arbitrary integer carries is the proof's strict
descent and invariant-core argument. The other infinite assertions require
their recorded mathematical proofs: finite-bank rigidity, the all-parameter
closed family, the sharp bound for every positive real slope, and the infinite
conditional padded language are not extrapolated from their samples.
The almost-sure theorem L4601 is wholly noncomputational. This entry point
does not certify actual-source entry, cofinal cut selection, an infinite
ordinary realizer, or any proof standing beyond author checks.
