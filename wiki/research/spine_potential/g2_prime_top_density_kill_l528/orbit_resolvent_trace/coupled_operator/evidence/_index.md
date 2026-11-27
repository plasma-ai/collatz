---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/evidence
desc: Exact finite pair, source, support and grid controls, together with numerical contour and radial first tests for the coupled resolvent argument.
tags: []
sources: []
created: 2026-10-26T15:30:00Z
updated: 2026-10-26T15:48:04Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/evidence/main.py`
from the repository root. The run takes several minutes and reads no
cached success outputs. The `--quick` option uses the same finite domain.

The finite pair identity is checked with exact Gaussian rationals on
17 entries in the declared seed/map families, three nonzero complex
parameters and six cut
lengths. The controls include repeated states, complete ternary basin
sources, signed positive cycles, and finite quinary histories. Exact
rational tests also check the scalar-blend source equation with its
terminal, dyadic phase coupling, finite projector inequalities, and
spatial dilation inequalities.

The retained L4401 generator constructs the sparse-error comparison
sequence. Its source 767, baseline cycle entry at time 39, and filter
clusters are recomputed. All other inputs are explicit in the two
`util/` modules. These modules write no results into the corpus.

The radial and contour integrals use mpmath at 40 or 45 decimal digits.
Those are numerical first tests with unvalidated quadrature tails,
not certified error bounds or proofs of the infinite estimates.
The analytic statements in
[[theory/g2_divergence/L4402_coupled_resolvent_space/_index|L4402's coupled-space
proof]] and
[[theory/g2_divergence/L4403_finite_orbit_pair_identity/_index|L4403's finite
identity proof]] stand on their written arguments. No finite quinary
history is used to infer divergence.
