---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/pointwise_returns/evidence
title: "Exact pointwise-return evidence"
desc: "Exact finite edge construction, completion counterexamples, critical-tape bounds, literal correction products and a guarded complete finite exceptional-return search."
tags: []
sources: []
created: "2026-10-29T17:08:00Z"
updated: 2026-10-29T17:19:01Z
---

# Exact pointwise-return evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/pointwise_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/pointwise_returns/evidence/main.py|main.py]]: ...

***

Run the full check from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/pointwise_returns/evidence/main.py
```

Default and `--quick` have identical coverage, normally under ten seconds
and 1 GiB. The dependency is the repository environment (`tools`, NumPy
and the Python standard library). Integer and Fraction arithmetic is
exact; the finite search checks overflow before every NumPy multiplication.
No floating-point logarithms decide an obligation. `Checker` reports
failures and preserves nonzero exit under `python -O`. No cached output
is read; optional `--outdir` writes disposable JSON to working storage.

The retained `assets/fixtures.json` contains exact block pairs, the
short forbidden factor, declared finite domains, extremal ordinary
pair and expected finite counts. Its witnesses come from enumerating
literal words and the complete finite pair domain stated on the owner.
The checker rebuilds the identity edges by solving for the next offset,
replays literal segments, and reruns the full finite pair domain.

The five groups check:

* Every identity edge for radii and widths (1,1), (3,4), (7,8), with
  all three native maps; the general forbidden factor and the shorter
  positive-three factor at (7,8), permitting partial end blocks.
* Exact offset-thirteen and offset-five block identities, literal
  negative cycles, and finite dense/sparse concatenations.
* The critical tape's exact multiplier inequalities through clock
  10000, with no two zeroes and no six ones in the checked prefix.
* Rational correction products for the ordinary pair (7,3) and both
  native cycle pairs; 39800 unit-spacing instances and the rational
  necessary-length examples.
* All 799971 ordinary pairs in the owner's finite domain, with a
  hard failure if any pair has not reached its stated stopping event
  by clock 2000. The actual maximum stopping clock is 220.

The analytic proofs, not these finite checks, supply forbidden factors
for every bound, the infinite formal examples and the conditional
logarithmic exceptional count. There is no positive ordinary divergent
realization, arbitrary-H2 cover or full output-envelope supplier here.
