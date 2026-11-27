---
name: theory/g2_divergence/L4771_charged_periodic_power_bound
title: "Charged periodic comparison for an original power"
desc: "A repeated literal future has a uniform bound paying its prefix and reduced-period heights; height-reaching exact-power cubes form a finite class."
tags: []
sources: []
id: L4771
statement: |
  Assume L4770. For each epsilon>0 there is a real C_epsilon with the
  following property. Let A,D be positive integers, B an integer, M>=0
  an integer, and x=(A*3^M+B)/D a positive ordinary integer. Let W U^r
  be an accepted literal word under f_d(z)=(3^d*z+2^d)/2^(d+1), with
  all departure depths and endpoint depths in {2,3}, W possibly empty,
  U nonempty and r>=1 an integer. Write (T_W,O_W,E_W) and (t,o,E)
  for their affine word data, and E/(3^o-2^t)=e/q in lowest terms.
  With H_c=|B|+8D and kappa(h)=|h|/(2^v_2(h)*3^v_3(h)),
  T_W+r*t <= v_2(A)-v_2(D)+log_2 kappa(A)+log_2 H_c
  +(1+epsilon)*O_W*log_2(3)+(2+epsilon)*log_2 q
  +epsilon*log_2 max(A*3^M,H_c)+C_epsilon.
  Consequently, for each fixed real C0, only finitely many triples
  (a,W,U), a>=0 an integer with integral Z_a=7*(3^(3a+2)-1)/22 in
  {z>=4:v_2(z) in {2,3}}, have an accepted prefix W U^3 satisfying
  T_W<=t/3 and (3a+2)*log_2(3)<=T_W+3*t+C0.
status: proved
tier: 0
depends_on: ["L4770"]
created: 2026-10-27T20:36:00Z
updated: 2026-10-27T20:36:00Z
---

# Charged periodic comparison for an original power

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4771_charged_periodic_power_bound/_proof|_proof]]: The original power and canonical periodic point give two coordinates, with every prefix and denominator height displayed.

***

**Standing.** Author-recorded conditional proof, tier 0, through
[[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770's paid two-coordinate inequality]].
Its classical Subspace-Theorem premise is inherited. No independent
review, effective constant, or unrestricted boundary exclusion is asserted.

Use Dset={z>=4:v_2(z) in {2,3}} and
f_d(z)=(3^d*z+2^d)/2^(d+1). A word is accepted when all its actual
departures have the stated depths and all endpoints remain in Dset.
The last block leaving Dset is excluded. The affine data of V are
(T_V,O_V,E_V), defined by 2^T_V*f_V(x)=3^O_V*x+E_V.

In the statement D is an integer denominator, distinct from Dset.
The source x=(A*3^M+B)/D is one fixed ordinary positive integer
through every cut. Both W and U may vary; U is nonempty and need not
be primitive. Reduce E_U/(3^O_U-2^T_U)=e/q to positive coprime integers.
All original coefficients, the prefix, and the period denominator are paid.

The [proof](_proof.md) gives the sharper target-sensitive bound as well
as the displayed envelope. For the original boundary family
Z_a=7*(3^(3a+2)-1)/22, it also proves: for each fixed C0, only finitely
many accepted triples (a,W,U), with integral Z_a in Dset, satisfy
T_W<=T_U/3 and (3a+2)log_2(3)<=T_W+3T_U+C0 for a prefix W U^3.
The period can have arbitrarily many internal switches.

## Roadmap and verification

The restricted cube conclusion does not force a cube in an arbitrary
future. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/_index|The continuation sketch]] keeps the unpaid
amortized target and changing-centre cost, uniform run cost, growing
primitive pasts, and unrestricted H2 coverage open.

Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/evidence/_index|exact power, nonpower and periodic-boundary evidence]].
The finite checks preserve original parameters and literal boundary guards;
they neither estimate a universal constant nor give a cofinal joint count.
