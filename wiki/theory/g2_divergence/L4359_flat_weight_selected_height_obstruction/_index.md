---
name: theory/g2_divergence/L4359_flat_weight_selected_height_obstruction
title: "Flat normalized weights do not bound selected height"
desc: "A proved-divergent constant-multiplier integer orbit has flat source weights, bounded alignment and cofinal selectors, but every selected coefficient norm is exponential."
tags: []
sources: []
id: L4359
statement: |
  For V(x)=ceil(3x/2) from x_0=1, write
  2^t x_t=3^t x_0+E_t, w_t=(3^t+E_t)/2^t=x_t,
  a_t=floor(log_3 w_t), r_t=E_t 2^(-t) mod 3^a_t,
  u_t=(x_t-r_t)/3^a_t. Then u_t belongs to {1,2}, the full source
  weights are less than four, and its integral recurrence has modified
  multiplier 1 or 3 and bounded digits. Normalized count discrepancy
  from t log_3 2 is bounded, and every alignment spread is at most two.
  The quotient parity is aperiodic with cofinal integral odd-next
  selectors. Nevertheless every selected order-m form
  N_0=sum_i gamma_i u_(t_i)+mu has H=sum_i |gamma_i|+|mu|>=2^(m-1).
  Moreover v_2(u_t)<=1 and cofinally many u_t=2 are present-dominated
  for the numerical envelope 3v_2(u_(t+s))-2s. Thus replacing original
  Collatz H2 by this normalized-depth envelope does not restore a
  generic selected subexponential-height theorem.
status: proved
tier: 0
depends_on: [L4350]
created: 2026-10-26T16:20:00Z
updated: 2026-10-31T22:10:48Z
---

# Flat normalized weights do not bound selected height

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4359_flat_weight_selected_height_obstruction/_proof|_proof]]: A proved-divergent constant-multiplier integer orbit has flat source weights, bounded alignment and cofinal selectors, but every selected coefficient norm is exponential.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The whole L528 statement remains open.

The [proof](_proof.md) establishes the proposition and its scope.

[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358's proof is the source of the mantissa calculation and finite-net argument re-run here for the V orbit]],
as method lineage: the proof verifies the V hypotheses directly and
consumes no sentence of L4358's statement, so L4358's refutation as
stated does not reach this card.

The dependency [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies integral selection from aperiodic binary output rows]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch records the role of this result and the remaining selected-height gap]].

**How to verify.** Read the proof. Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite inputs and controls]];
the infinite assertions depend on the written proof.

## Roadmap

The stated proposition is proved at author standing. It supplies no uniform
selected-height bound on a hypothetical divergent positive H2 orbit.
