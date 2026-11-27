---
name: theory/g2_divergence/L4370_last_phase_target_small_source
title: "Constant-cost last-phase targets have small source"
desc: "Two full-phase columns realize 3e_m at coefficient cost at most six, but the corresponding actual sources tend to zero and every later nonzero surplus is bounded above by a quantity tending to zero."
tags: []
sources: []
id: L4370
statement: |
  For every R>=1 and m>=1, with the phase rows of L4368, two phase
  columns admit integral coefficients of l1 norm at most six whose sum
  is 3e_m in Z^(m+1). They may be taken on the two sides of an isolated
  last-row jump, with the weighted combination 3 times the first column
  minus the last at the circle cut when required.
  Suppose one fixed positive shortcut orbit has finite c_infinity and
  provides clean actual starts in the selected adjacent cells for orders
  m tending to infinity. The construction has a nonzero initial source
  S_m tending to zero, and initial value zero. Every nonzero later
  complete primitive image has surplus at most
  -log_2(1-3z_0|S_m|), once 3z_0|S_m|<1. Thus this constant-cost
  completion cannot supply unbounded primitive surplus. This conclusion
  does not apply to arbitrary growing non-scalar combinations.
status: proved
standing: stale
tier: 0
depends_on: ["L4368", "L4365"]
created: 2026-10-26T22:00:00Z
updated: 2026-10-31T20:26:15Z
---

# Constant-cost last-phase targets have small source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4370_last_phase_target_small_source/_proof|_proof]]: Two full-phase columns realize 3e_m at coefficient cost at most six, but the corresponding actual sources tend to zero and every later nonzero surplus is bounded above by a quantity tending to zero.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This result does not prove L528.
It is stale because it rests on L4365, which is stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4368_full_phase_integral_lattice/_index|L4368 supplies the lifted jump representation]]; [[theory/g2_divergence/L4365_small_source_shifted_surplus/_index|L4365 bounds every nonzero shifted surplus when the initial source is small]].

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/pd_phase_completion|The height analysis gives the distinct unshifted-selector cost and an exact full-digit control]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite domains, arithmetic and limitations]].
The infinite conclusion rests on the written proof, not on finite samples.

## Roadmap

The proposition is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|whole-target sketch retains the selected primitive-height gap]].

Lifting the stale mark needs an independent re-verification of the whole card, once L4365 is re-verified.
