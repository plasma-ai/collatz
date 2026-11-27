---
name: theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget
desc: "On one nonrepeating positive integer orbit, large fresh-side inverse clocks have a sublinear distribution bound and summable total mass."
tags: []
sources: []
id: L6009
statement: |
  Let x_s=T^s(n), s>=0, be a nonrepeating positive integer shortcut
  3x+1 orbit, with A_s=3^(number of odd inputs before s)/2^s and
  finite L=lim_s x_s/A_s. Define beta_s by L6008. For every epsilon>0,
  #{s>=0:beta_s>=epsilon}<=32*(L/epsilon)^(999/1000).
  Consequently for every real p>999/1000,
  sum_s beta_s^p<=[32p/(p-999/1000)]*L^p.
  In particular sum_s beta_s<=32000*L, and the constant at
  p=1999/2000 is 63968. No lower arrival estimate, smaller-source
  JOIN construction, or cycle exclusion is asserted.
status: proved
tier: 0
depends_on:
  - L6000
  - L6008
created: 2026-10-26T10:34:14Z
updated: 2026-10-26T10:34:14Z
---

# theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_proof|_proof]]: Disjoint side basins, rare maximizing heads, and orbit-state compression prove a subcritical clock budget.

[[theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/evidence/_index|evidence/]]: Exact exponent certificates and finite integer-parity counts supporting the subcritical fresh-side budget.

***

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the actual-orbit state count and finite real completion]].
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 supplies attained inverse clocks, maximizing prefixes, and the side formulas]].
The [proof](_proof.md) counts distinct positive integer sources for long
maximizing paths and distinct backbone states for short ones.

The conclusion keeps one fixed positive integer orbit. It permits all
inverse lengths and odd counts, and uses no formal-word majorant in
place of the actual sources. The bound concerns inverse clocks; it is
not a bound on the original annular signed energy.

## Verification

Author-recorded, conditional on the stated author-recorded premises;
no independent review or formal verification is asserted.
The [evidence](evidence/_index.md) checks exact exponent certificates
and finite parity counts. The infinite conclusion follows from the proof,
not an extrapolation of those tests.

From the repository root run:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/evidence/main.py
~~~

## Roadmap

The stated upper estimate is proved at author standing.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/fresh_side_clocks|fresh-side construction]]
still needs a lower arrival estimate for actual sources, or a direct
consumer in the original signed-transport argument. Neither is supplied here.
