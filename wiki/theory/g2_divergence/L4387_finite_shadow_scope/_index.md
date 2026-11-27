---
name: theory/g2_divergence/L4387_finite_shadow_scope
title: "Finite shadow cylinders and horizon-dependent events"
desc: "Finite floor cylinders preserve specified rows but do not supply original orbit admissibility; event labels depend on the horizon."
tags: []
sources: []
id: L4387
statement: |
  For one positive shortcut orbit put z_t=x_t+1, P_t=3^O(t),
  2^t z_t=P_t z_0+E_t, c_t=E_t/P_t, ell_t=floor(log_3((P_t+E_t)/2^t)),
  k_t=O(t)-ell_t. Fix an integer h>=0 and a finite nonempty W with available
  J_j=ell_j-h in [0,O(j)], M_j=3^J_j, r_j=z_j mod M_j, u_j=(z_j-r_j)/M_j.
  For N>=max W set xi_N=z_0+c_N and f_j=(P_j/2^j)(c_N-c_j).
  Then floor(3^(h+k_j)xi_N/2^j)-u_j=floor((r_j+f_j)/M_j).
  On an event-free W, the common floor cylinder has positive length.
  For all N>=max W, event-freeness is equivalent to
  xi_N<min_(j in W)(u_j+1)2^j/3^(h+k_j).
  The original finite bank can change from event-free to eventful as N grows
  without changing any original row or its complete fixed-seed pair.
  The positive seed x_0=5, W={0}, h=0 is clean at N=2 and eventful at N=3.
  A point in the floor cylinder need not be the actual horizon parameter:
  xi_2=20/3, whereas 13/2 has the same floor in [6,7).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:13:00Z
updated: 2026-10-31T22:10:48Z
---

# Finite shadow cylinders and horizon-dependent events

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4387_finite_shadow_scope/_proof|_proof]]: Finite floor cylinders preserve specified rows but do not supply original orbit admissibility; event labels depend on the horizon.

***

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed. L528 remains open.

**Context.** The statement follows from the prefix identity alone, so no claim is a premise. [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358's quotient bound illustrates the integer consumer in the proof's remarks]], and [[theory/g2_divergence/L4362_adaptive_inverse_admissibility/_index|L4362's floor code illustrates the extra decoder requirement]]; neither enters the argument for a clause of the statement.

The [proof](_proof.md) includes the exact scope and controls.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch records what remains necessary for L528]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the finite domains and arithmetic model]].
The infinite conclusions use the written deductions, not the samples.

## Roadmap

The stated result is complete at author standing. The same-bank cofinal odd-next and selected-height inputs remain open.
