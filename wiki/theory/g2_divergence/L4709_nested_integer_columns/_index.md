---
name: theory/g2_divergence/L4709_nested_integer_columns
title: Eventual odd source-zero step on nested integer-orbit supports
desc: A fixed lattice of three state coordinates forces the full source-zero image step to stabilize at a positive odd integer; fixed selected values retain their odd defect.
tags: []
sources: []
id: L4709
statement: >-
  Let x_t be the shortcut orbit of a nonzero integer n for the map with
  even branch x/2 and odd branch (a*x+b)/2, where a>2 is odd and b is 1 or -1.
  Put z_t=(a-2)*x_t+b and let F_t(X) be the integer affine polynomial
  obtained from the first t parity bits, so F_t(n)=2^t*z_t and its leading
  coefficient is (a-2)*a^o_t, where o_t counts those odd bits. Fix an integer
  T>=0 and an infinite set J of nonnegative integers containing 0.
  For each S in J use the coordinates j in J with j<=S,
  the rows R_0j=z_(T+j), R_1j=z_(T+j+1), E_j=z_(T+j+2), and the
  two-row image matrix Phi whose jth column is the coefficient pair of
  2^(S-j)*F_(T+j+2). Let h_S>=0 generate the first image coordinates
  Phi_0*q of integer vectors with q_0=0, Rq=0 and E(q)=0.
  Then h_S is eventually one fixed positive odd integer. Further, put
  p=a^o_T. If a fixed positive integer y=2^r*u, with integer r>=0 and
  positive odd integer u, is feasible for
  integer q with q_0=1, Rq=0 and E(q)=p*y at one support, then at all
  sufficiently late supports the maximum attainable gcd(alpha,u), where
  alpha=(Phi*q)_0/p, is one fixed g_*. The maximum primitive quality
  2^v2(A*n+B)/(abs(A)+abs(B)) over these lifts tends to abs(n)/(u/g_*),
  where (A,B) is the full-gcd-normalized image. No uniform onset or
  coefficient-price bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T22:28:42Z
---

# Eventual odd source-zero step on nested integer-orbit supports

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4709_nested_integer_columns/_proof|_proof]]: Stabilized integer state columns give an odd source-zero circuit at every late endpoint; support divisibility and a fixed congruence class give the two limiting conclusions.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The [proof](_proof.md) uses finite generation in Z^3 and divisibility
under support extension. No independent review is claimed.

The first anchor is fixed. Neither H2 nor divergence is assumed.
Consequently the statement also holds on signed cycles and on every
integer orbit of the quinary control. Fixed-denominator rational orbits
share the lattice argument, so an odd step does not characterize ordinary
integer realization. The source cap and nonvanishing remain separate.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/changing_supports|changing-support analysis]]
states the price gap, complete halving obstruction to uniform onset,
and the positive-congruence repair. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|executable evidence]]
checks literal odd circuits, column modules and fixed-value optima.
These finite checks do not prove L528 or supply a cofinal image direction.

## Roadmap

- [x] Eventual positive odd source-zero step and fixed-value odd-defect
  invariance on every infinite nested integer-orbit support.
- [ ] A coefficient-price bound for the late source-zero circuits; the
  finite-generation argument gives none.
- [ ] A cofinal supply of nonzero primitive images whose guaranteed
  precision outruns their height on actual divergent H2 supports. The
  [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/changing_supports|changing-support analysis]]
  states this open link; this claim alone cannot supply it, since it
  also holds on signed cycles and quinary orbits.
