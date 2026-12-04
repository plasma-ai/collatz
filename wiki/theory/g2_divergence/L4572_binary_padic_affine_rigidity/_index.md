---
name: theory/g2_divergence/L4572_binary_padic_affine_rigidity
title: Affine rigidity of an incomplete binary 2-adic digit set
desc: "An affine embedding of the entire binary digit set for denominator at least four is a prefix map or a complemented prefix map; the full alphabet at denominator two is an exact countercontrol."
tags: []
sources: []
id: L4572
statement: |
  Let P be odd, Q=2^v<P with v>=2, rho=Q/P, and
  C={(1-rho) sum_(i>=0) s_i rho^i : s_i in {0,1}} in Q_2.
  If alpha,beta belong to Q_2, alpha is nonzero, and alpha C+beta
  is contained in C, then for a finite binary word w of length j>=0,
  the affine map is either z -> r_w+rho^j z or
  z -> r_w+rho^j(1-z), where
  r_w=(1-rho) sum_(i<j) w_i rho^i. Conversely both forms embed C in C.
  The denominator hypothesis is necessary: for Q=2, C=Z_2 and
  multiplication by 3 is an affine automorphism outside these forms.
  No assertion about a map defined only at one point of C is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:44:31Z
updated: 2026-12-04T02:12:50Z
---

# Affine rigidity of an incomplete binary 2-adic digit set

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4572_binary_padic_affine_rigidity/_proof|_proof]]: The first two moments of the finite cylinder representatives determine the normalized affine map, because averaging loses fewer valuation bits than the denominator supplies.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
finite cylinder moments, with an explicit valuation bound for their
averaging errors. It assumes neither a real affine identity nor a
probability measure with 2-adic values. No independent review is recorded.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/rigidity_limits|The application analysis distinguishes whole-cylinder rigidity from coverage of one ordinary integer source]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py --source-maps-only`.
The exact finite moments and affine-permutation tests are controls for
the argument; their finite range is not its proof.

## Roadmap

The stated whole-domain classification is proved at author standing.
It does not provide the domain hypothesis for a source-adapted map.
