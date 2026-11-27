---
name: theory/g2_divergence/L9447_rotation_charged_sparse_occupancy
title: Rotation-charged occupancy for one or two phase rows
desc: "A computable closest-return budget controls three successive refinement annihilators for every character of support at most two."
tags: []
sources: []
id: L9447
statement: |
  Let rho=log_3 2, M>=1, K_d=ceil(d rho), and
  eta_M=min_(1<=d<=M) min(2^d-3^(K_d-1),3^K_d-2^d)/2^d.
  Put Q_M=max(1080,ceil(2/eta_M)). For H>=40Q_M, define
  C_s(theta)=c(H 3^frac(theta-s rho)), 0<=s<=M,
  where c_j(x)=(floor(3^(j+1)x)-3 floor(3^j x)) mod 2,
  j=0,1,2. For every nonzero lambda in F_2^(M+1) with support
  size at most two, the Lebesgue measure in theta in [0,1) of
  sum_s lambda_s C_s(theta)=0 is at most 107/270, strictly below 2/5.
  In the original-pd phase notation H=3^h R, R>=1, it suffices to choose
  3^h>=40Q_M; this budget is uniform in the one limiting R.
status: proved
tier: 0
depends_on: [L9446]
created: 2026-10-28T08:57:55Z
updated: 2026-10-28T09:21:16Z
---

# Rotation-charged occupancy for one or two phase rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9447_rotation_charged_sparse_occupancy/_proof|_proof]]: Rational block averaging, a weighted prefix estimate and the two phase sectors give the charged sparse occupancy bound.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. The conclusion concerns only characters
with one or two selected rows.

The [proof](_proof.md) uses a short-interval comparison with a rational
slope, retains arbitrary affine offsets, and pays for the two actual
clock sectors. The budget eta_M is a positive rational number computed
from powers of two and three; no irrationality-measure theorem is used.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/pair_occupancy/_index|The research account states the remaining higher-support and original-source requirements]].
In particular, this does not assert full parity rank, an actual occurrence
rate, or unbounded primitive surplus. It settles the sparse part of the
short-interval occupancy gap at a rotation-dependent refinement budget.

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/pair_occupancy/evidence/main.py`.

## Roadmap

The support-at-most-two conclusion is proved at author standing.
Growing-support characters still need a weighted or exact-clock
resonance estimate. The full original-source certificate remains a
separate requirement even if that estimate is obtained.
