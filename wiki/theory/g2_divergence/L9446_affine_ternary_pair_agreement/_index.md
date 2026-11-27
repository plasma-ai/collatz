---
name: theory/g2_divergence/L9446_affine_ternary_pair_agreement
title: Affine agreement of three ternary digit parities
desc: "Distinct integral dilations have three-digit parity agreement at most eight over twenty-seven, uniformly in both affine offsets."
tags: []
sources: []
id: L9446
statement: |
  Define c(x) in F_2^3 by c_j(x)=(floor(3^(j+1)x)-3 floor(3^j x)) mod 2,
  j=0,1,2. If m,n are distinct positive integers and alpha,beta are real,
  the Lebesgue measure in [0,1) of c(mx+alpha)=c(nx+beta) is at most 8/27.
  This bound is attained for m=1,n=2,alpha=0,beta=13/27.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:57:55Z
updated: 2026-10-28T09:21:16Z
---

# Affine agreement of three ternary digit parities

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9446_affine_ternary_pair_agreement/_proof|_proof]]: Period reduction, an exact Chinese remainder count and a bounded 27-residue variance give a uniform affine pair bound.

***

**Standing.** Author-recorded proof with exact finite arithmetic, tier 0.
No independent examination or Lean warrant is claimed.

The [proof](_proof.md) reduces all affine offsets to 27 breakpoints,
all large coprime dilation products to a variance bound, and the remaining
products to 156 explicitly enumerated coprime pairs. The retained checker
recomputes these cases and compares the Chinese remainder formula with
an independent interval sweep.

[[theory/g2_divergence/L9447_rotation_charged_sparse_occupancy/_index|L9447 uses this bound on short intervals to control characters supported on at most two actual-clock phase rows]].
The result concerns phase functions. It neither supplies actual integer
occurrences nor bounds a selected certificate's primitive height.

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/pair_occupancy/evidence/main.py`.

## Roadmap

The stated pair bound is proved at author standing. A bound for growing
character support requires additional arithmetic restrictions; the
proof includes countertests to an unrestricted extension.
