---
name: theory/g2_divergence/L4986_p5_perturbed_auxiliary_forms
title: 'Small auxiliary forms for perturbed affine gaps'
desc: |
  A direct pigeonhole construction controls one integer auxiliary form; nonzero evaluation remains separate.
tags: []
sources: []
id: L4986
statement: |
  Let epsilon_j be any sequence in {0,1}, q=8/9, t=1024/2187,
  delta_k=sum_(j=1)^(k+1)epsilon_j-epsilon_1, e_k=k(k-1)/2+delta_k and
  F(T)=sum_(k>=0)q^e_k*T^k, with F(t) evaluated in Q_2.
  For every sufficiently large even n put
  ell=n/2 and m=9n. There is a nonzero integer vector X=(X_0,...,X_n)
  with log_2 max_j|X_j| <= (7 log_2(3)/12)n^2+O(n log n), uniformly
  in epsilon, such that Q_X(T)=sum_j X_j*q^(mj)*T^j and
  P_X=[Q_X F]_(degree<=m) have zero remainder coefficients at
  m+1,...,m+ell. The vector may be chosen with (P_X(t),Q_X(t))!=(0,0).
  The odd integer D=3^(m^2+n^2+8m+n) clears this pair, its height is
  less than 4D max_j|X_j|, and
  v_2(D[Q_X(t)F(t)-P_X(t)]) >= V=3m(m+2ell+1)/2+10(m+ell+1),
  allowing infinity. Consequently valuation minus the stated height bound
  is at least [135-(991/12)log_2(3)]n^2-O(n log n), tending to infinity.
  This does not assert that the evaluated remainder is nonzero.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:59:24Z
---

# Small auxiliary forms for perturbed affine gaps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4986_p5_perturbed_auxiliary_forms/_proof|_proof]]: Pigeonholing the exact integer rows gives one small form; minimality prevents a zero pair.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted. The [proof](_proof.md) establishes only the stated scope.

## Roadmap

The proposition is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/_index|The arithmetic-precision sketch keeps the full P5 count and fixed-source H2 supplier separate from these scoped results]].

**How to verify.** Read the argument and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/_index|the deterministic exact checks at their declared finite scope]].
