---
name: theory/g2_divergence/pole_excursions/L4603_finite_bank_reset_rigidity
title: "Finite-bank resets become exact identities above a height threshold"
desc: "Finite-bank resets become exact identities above a height threshold."
tags: []
sources: []
id: L4603
statement: |
  For the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x,
  let T_W be the affine composite of the branches (3x+1)/2 (letter 1)
  and x/2 (letter 0) along a parity word W, first letter applied first.
  Let F be a finite nonempty set of rational affine maps a*x+b with a>0.
  Set beta=max_F |4*b+1-a|/a and let sigma be the minimum positive value
  |a'-3^k*a|/max(a',3^k*a) over slopes in F and integers k. Then sigma>0.
  Choose M_F>max(4*beta/sigma,(1024/sigma)^40,1). Any actual paired
  T-orbit segments x_0,...,x_L and y_0,...,y_L of the same length L,
  each with no repeated value and all values at least M_F, with
  y_0=phi(x_0) and y_L=psi(x_L) for phi,psi in F, have the affine word
  identity T_Z*phi=psi*T_U, where U and Z are the parity words of
  x_0,...,x_(L-1) and y_0,...,y_(L-1). There is no length bound.
  Consequently if a divergent input has relations y_t=phi_t(x_t),
  phi_t in F, to one ordinary output at cofinally many common times t,
  the output diverges and every sufficiently late path between
  successive such relations is an affine identity.
  All recurrent endpoint slopes then lie in one power-of-three class.
  For F={P,B2,B3} with P(x)=(17x-15)/32, B2(x)=(17x-75)/32 and
  B3(x)=(17x-55)/32, sigma=2/3, beta=285/17 and M_F=1536^40+1 suffice.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-31T21:28:12Z
---

# Finite-bank resets become exact identities above a height threshold

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4603_finite_bank_reset_rigidity/_proof|_proof]]: Exact proof, controls and limitations of L4603.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or Lean warrant is claimed. The frontmatter is the exact statement;
the [argument](_proof.md) supplies its proof and scope.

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
