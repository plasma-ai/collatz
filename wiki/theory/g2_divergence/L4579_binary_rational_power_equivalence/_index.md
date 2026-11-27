---
name: theory/g2_divergence/L4579_binary_rational_power_equivalence
title: "Binary integer orbits and a rational-power window"
desc: "A positive growing binary residue orbit is equivalent to a nearest-integer rational-power window, with its boundary cases explicit."
tags: []
sources: []
id: L4579
statement: |
  Let p>q>=2 be coprime integers, D=p-q, and lambda=p/q.
  There is an infinite integer orbit y_n>=2 with digits s_n in {0,1},
  y_n=q u_n+s_n and q y_(n+1)=p y_n-D s_n, if and only if
  there is xi>0 such that ||xi lambda^n||<=1/p for every n>=0,
  where ||.|| is distance to the nearest integer.
  For such an orbit, xi=lim_(n->infinity)u_n/lambda^n>0,
  u_n is the nearest integer to xi lambda^n, and
  y_n=ceil(q xi lambda^n). The ceiling arguments are nonintegral.
  The fixed integer states 0 and 1 correspond to xi=0 and are excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T12:08:07Z
---

# Binary integer orbits and a rational-power window

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4579_binary_rational_power_equivalence/_proof|_proof]]: A positive growing binary residue orbit is equivalent to a nearest-integer rational-power window, with its boundary cases explicit.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

The [proof](_proof.md) states the complete hypotheses and the scope of its exact finite component, when one is used.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/_index|The coherent occupancy account places this result in the paid occurrence and original-source sketch]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py`.
The evidence covers the stated finite reductions and controls; it does not replace the infinite arguments.

## Roadmap

The displayed statement is proved at author standing. Uniform growing-support occupancy and the selected nonzero original-source surplus remain separate open requirements in the linked research account.
