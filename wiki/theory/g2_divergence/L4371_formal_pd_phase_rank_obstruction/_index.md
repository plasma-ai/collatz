---
name: theory/g2_divergence/L4371_formal_pd_phase_rank_obstruction
title: "A bounded-depth formal pd phase-rank obstruction"
desc: "An explicit positive-drift depth-two formal tape has finite deposit and cofinal pd times while its ideal pd columns have rank at most 512 at order 512; it fails fixed-seed branch admissibility."
tags: []
sources: []
id: L4371
statement: |
  Put rho=log_3(2), h_t=3^ceil(t rho)/2^t, q=101/100, and
  epsilon_t=1 exactly when t is not 2 modulo 3 and h_t>=q.
  Interpret depth as the following run length of ones and pd as a suffix
  maximum of 3d_t-2t in this formal infinite word. Depths are at most two,
  H2 holds, and every block of length 84 has at least 53 ones, with
  3^53>2^84; the formal total deposit is finite. No pd phase lies in
  the arc h_t<q. For every 1<R<4/3 and every real phase offset eta,
  evaluate the L4368 columns N_0,...,N_512 at x_t=3^frac(eta-t rho).
  Restricted to these pd starts they have rational rank at most 512, although their
  full-phase rank is 513. The formal deposit permits the consistent
  parameter R=(3+c_infinity)/(1+c_infinity) in (1,8/7]. This infinite
  word is not the positive integer orbit with z_0=3: its branch at t=4
  is inadmissible. No fixed positive integer realization is asserted.
status: proved
tier: 0
depends_on: ["L4368"]
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T21:58:37Z
---

# A bounded-depth formal pd phase-rank obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4371_formal_pd_phase_rank_obstruction/_proof|_proof]]: An explicit positive-drift depth-two formal tape has finite deposit and cofinal pd times while its ideal pd columns have rank at most 512 at order 512; it fails fixed-seed branch admissibility.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. This result does not prove L528.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4368_full_phase_integral_lattice/_index|L4368 defines the phase columns and proves their full rank]]. The formal word and finite exact gap certificate are supplied here.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/pd_phase_completion|The consuming sketch records actual bounded-depth admissibility as the missing coverage input]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite domains, arithmetic and limitations]].
The infinite conclusion rests on the written proof, not on finite samples.

## Roadmap

The proposition is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|whole-target sketch retains the selected primitive-height gap]].
