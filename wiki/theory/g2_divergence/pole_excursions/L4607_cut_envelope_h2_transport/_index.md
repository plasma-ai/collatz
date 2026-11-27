---
name: theory/g2_divergence/pole_excursions/L4607_cut_envelope_h2_transport
title: "Complete excursion envelopes transfer H2 across unbounded interiors"
desc: "Complete excursion envelopes transfer H2 across unbounded interiors."
tags: []
sources: []
id: L4607
statement: |
  Let x,y be one actual pair of positive shortcut orbits, with common
  cofinal cuts t_j and equal-length literal word pairs U_j,Z_j between
  successive cuts, each Z_j ending in zero. Define
  E_j=max_{0<=s<|Z_j|}(3*d_Zj(s)-2*s), with d_Zj the completed odd-run
  length. If E_j<=3*d_x(t_j)+C for a fixed C>=0, then
  D_y(t_i)<=D_x(t_i)+C at every cut. Consequently cofinal input pd cuts
  of bounded depth give H2 for y; positive finite affine endpoint relations
  also transfer divergence. No uniform bound on internal states is needed.
  The argument constructs an explicit parametric P-to-P word language
  containing arbitrarily large canonical slope excursions, with C=0,
  original input prefix payment and cofinal global input pd cuts of depth
  17. If an ordinary positive source realizes its entire input tape, its
  original P companion is a smaller positive divergent H2 source.
  No ordinary infinite realizer or arbitrary-source coverage is asserted.
status: proved
tier: 0
depends_on: [L4506, L4600, L4605]
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:38:53Z
---

# Complete excursion envelopes transfer H2 across unbounded interiors

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4607_cut_envelope_h2_transport/_proof|_proof]]: Exact proof, controls and limitations of L4607.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or Lean warrant is claimed. The frontmatter is the exact statement;
the [argument](_proof.md) supplies its proof and scope.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 supplies the H2 envelope equivalence]]; [[theory/g2_divergence/pole_excursions/L4600_guarded_pole_returns/_index|L4600 supplies the fixed padding return]]; [[theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction/_index|L4605 supplies the unbounded closed excursions and their envelopes]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|The original-source excursion sketch]]
explains the implication toward L528 and the remaining actual-source gap.
This result does not settle L528.

## Roadmap

The stated proposition is complete at author standing. The linked sketch
keeps the occurrence and source-payment obligations separate.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/_index|exact evidence scope]].
From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/evidence/main.py
~~~
