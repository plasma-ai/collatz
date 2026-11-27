---
name: theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction
title: "Paid closed excursions have unbounded local depth debt"
desc: "Paid closed excursions have unbounded local depth debt."
tags: []
sources: []
id: L4605
statement: |
  For every integer r>=2 there are finite equal-length equal-weight words
  U_r,Z_r giving an exact P-to-P identity, P(x)=(17x-15)/32, with
  U_r starting 1(111100)^r, Z_r starting 0 followed by exactly 6r ones,
  and Z_r ending in zero. With terminal input guard 111110, the input
  word envelope is 15; the complete output word envelope is 18r-2.
  There are arbitrarily large positive ordinary n and integers R>=0,
  with 0<m=P(n)<n, realizing R common odd steps followed by this closed
  excursion, such that every input prefix through the return stays at
  least n, while at the excursion entrance D_x(R)=15, d_x(R)=5 and
  d_y(R+1)=6r. The input can be required to converge and to satisfy
  n=1 modulo 3. Hence no bound on D_y at a shallow input pd pole
  entrance can depend only on its input depth and a finite endpoint
  bank, even with an exact closed return and an originally paid prefix.
  No assertion about an infinite divergent realizing pair is included.
status: proved
tier: 0
depends_on: [L4604]
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:38:53Z
---

# Paid closed excursions have unbounded local depth debt

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction/_proof|_proof]]: Exact proof, controls and limitations of L4605.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or Lean warrant is claimed. The frontmatter is the exact statement;
the [argument](_proof.md) supplies its proof and scope.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4604_controlled_carry_return/_index|L4604 supplies the exhaustive controlled closure of the normalization carry]].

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
