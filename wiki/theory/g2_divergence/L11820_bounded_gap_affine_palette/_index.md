---
name: theory/g2_divergence/L11820_bounded_gap_affine_palette
title: "Bounded affine gaps force eventual identities"
desc: "A divergent ordinary input leaves every exceptional root of a finite bounded-gap affine palette; the particular two-map palette has no divergent tracking with both gaps at most five."
tags: []
sources: []
id: L11820
statement: "For positive shortcut T, suppose x_t=T^t(n) tends to infinity, y_s=T^s(m), and strictly increasing clocks t_j,s_j satisfy y_(s_j)=f_(i_j)(x_(t_j)) for maps from one finite rational affine palette with positive slopes. If both successive clock increments are at most a fixed B, every sufficiently late edge is an affine identity between its two literal word maps and palette maps. For the palette {(x-1)/2,(2x+3)/5} and B=5 such tracking is impossible. In the complete 15376 labelled edge tests for that palette there are exactly twenty positive literal nonidentity transitions, thirteen between the two maps, with largest input 46; the only identities are f-to-f with equal all-odd words of lengths one to five and g-to-g with both words 10 or both 1010. The actual transition (x,y)=(7,3) to (11,5) is a pointwise cross-coset exception."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T15:16:59Z
---

# Bounded affine gaps force eventual identities

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11820_bounded_gap_affine_palette/_proof|_proof]]: A divergent ordinary input leaves every exceptional root of a finite bounded-gap affine palette; the particular two-map palette has no divergent tracking with both gaps at most five.

[[theory/g2_divergence/L11820_bounded_gap_affine_palette/evidence/_index|evidence/]]: Local entry point for the exact retained finite witnesses and their scoped checks.

***

**Statement.** For positive shortcut T, suppose x_t=T^t(n) tends to infinity, y_s=T^s(m), and strictly increasing clocks t_j,s_j satisfy y_(s_j)=f_(i_j)(x_(t_j)) for maps from one finite rational affine palette with positive slopes. If both successive clock increments are at most a fixed B, every sufficiently late edge is an affine identity between its two literal word maps and palette maps. For the palette {(x-1)/2,(2x+3)/5} and B=5 such tracking is impossible. In the complete 15376 labelled edge tests for that palette there are exactly twenty positive literal nonidentity transitions, thirteen between the two maps, with largest input 46; the only identities are f-to-f with equal all-odd words of lengths one to five and g-to-g with both words 10 or both 1010. The actual transition (x,y)=(7,3) to (11,5) is a pointwise cross-coset exception.

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
supplies the stated scope. No independent review or formal verification
is claimed. L528 remains open.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/_index|The affine-return sketch]]
distinguishes complete conditional outputs from the missing unchanged-source
acquisition theorem. This claim does not construct an ordinary divergent source.

## Roadmap

The stated proposition is proved at author standing. The linked research
retains the separate common-future, output-envelope and arbitrary-H2 obligations.


## How to verify

Read the proof and run the [[theory/g2_divergence/L11820_bounded_gap_affine_palette/evidence/_index|exact finite checks]]
from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11820_bounded_gap_affine_palette/evidence/main.py
```
The infinite conclusions use the proof, not extrapolation of these tests.
