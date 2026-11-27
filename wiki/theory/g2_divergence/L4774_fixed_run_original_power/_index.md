---
name: theory/g2_divergence/L4774_fixed_run_original_power
title: "Fixed-run separation retaining the original power"
desc: "An ordered bank retains the original power and yields an all-epsilon bound for each fixed run count, conditional on the classical Subspace Theorem."
tags: []
sources: []
id: L4774
statement: |
  Assume the classical rational-place Subspace Theorem in the interface
  linked on this card. For every fixed integer K>=1 and real epsilon>0
  there is a real C(K,epsilon) such that the following holds. Let N>=20
  be an ordinary integer congruent to 20 modulo 30 with v_2(N) in {1,2},
  put Z_N=7(3^N-1)/22, and let w be any accepted literal word from Z_N
  under f_d(z)=(3^d*z+2^d)/2^(d+1), all departure and endpoint depths
  being in {2,3}. If w has at most K maximal runs, T=sum(d+1) and
  O=sum d satisfy T<=epsilon*(N+O)+C(K,epsilon). Consequently for
  every fixed K and eta>0 there is C'(K,eta) with T<=eta*N+C'(K,eta).
  No bound uniform in K is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:28:24Z
---

# Fixed-run separation retaining the original power

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4774_fixed_run_original_power/_proof|_proof]]: The source stays separate; opposite valuation orders reduce each fixed exceptional relation by finitely many contiguous mergers or finitely many ordinary sources.

***

**Standing.** Author-recorded conditional proof, tier 0. The classical
Subspace Theorem is an explicit premise, with its
[[../library/corvaja_zannier_2005_height_sunit_points/subspace_theorem|precise rational-place interface and unreconstructed source proof]].
No effective constant, uniformity in K, or independent review is asserted.

Write Dset={z>=4:v_2(z) in {2,3}}. An accepted word uses the actual
departure depth at every block and has all endpoints in Dset; the block
leaving Dset is excluded. A maximal run is a maximal string of equal
depths. Every cut belongs to the same ordinary positive source Z_N.

The [proof](_proof.md) includes the constant coordinate in the ordered
bank. All nonzero exceptional-relation coefficients, including the source
coefficient, enter its valuation spread. Already merged interiors remain
fixed by their pattern, and a one-coordinate relation has no guarded point.

## Roadmap and verification

The conditional fixed-K statement is proved. The
[[theory/g2_divergence/L4776_uniform_paid_power_bank/_index|uniform paid-bank estimate]] remains open; fixed-K constants
give no bound as K grows. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/_index|whole-target sketch]] retains growing-period, joint-count and
unrestricted-H2 obligations. Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/evidence/_index|exact finite bank checks]], which do not verify the
classical theorem or an ineffective constant.
