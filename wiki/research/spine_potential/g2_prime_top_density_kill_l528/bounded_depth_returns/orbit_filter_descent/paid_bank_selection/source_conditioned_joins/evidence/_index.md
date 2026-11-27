---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/evidence
title: Evidence for source-conditioned original joins
desc: Seven calibration models, every ternary state condition, finite inverse comparisons, source-position
  tests and native controls.
tags: []
sources: []
created: '2026-10-29T07:10:42Z'
updated: 2026-10-29T07:12:14Z
---

# Evidence for source-conditioned original joins

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/evidence/main.py
```

Default and `--quick` run the same finite checks, normally under one minute
and 2 GiB. Integer and rational arithmetic is used throughout, with failures
reported under `python -O` as well. Dependencies are the repository tools
package, the local `util/inverse_bank.py`, and the retained calibration solver
at the parent evidence path `../evidence/util/odd_state_alphabet.py` relative
to the owning research directory. All paths resolve from the entry point.
No product is written into the tree.

`assets/models.json` holds all 21 output words, the 366 exact state conditions
and the first four original slopes. The solver reconstructs the known
calibrations; the full below-floor search is not repeated here.
`assets/controls.json` fixes the four native sources, exact finite odd ceilings,
cycle vertices and multipliers. The entry point also recomputes the finite
pure/full source-class counts, the max-minus-min unit-pivot test through length
17, the no-adjacent-zero boundary probe through length 14, and two literal
paid examples with slope above one. It also reconstructs complete cycle
orbits for the first-join probe through 4000 native originals and 100 minus-map
originals. Those finite scopes are deliberate.

The claim evidence entry points for L11806–L11809 separately check the complete
boundary certificates, derived-bound pure-run tests, exact joining classes,
and complete smaller-original orbit unions. Their proofs, rather than these
finite surveys, justify the all-inverse-length and infinite-family statements.
All checks are author-recorded and supply no universal acquisition theorem.
