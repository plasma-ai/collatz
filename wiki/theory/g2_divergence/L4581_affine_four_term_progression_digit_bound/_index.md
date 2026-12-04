---
name: theory/g2_divergence/L4581_affine_four_term_progression_digit_bound
title: "A digit bound for four affine progression forms"
desc: "A nine-preimage carry calculation bounds every parity-code atom of four affine progression forms on the full two-torus."
tags: []
sources: []
id: L4581
statement: |
  For d>=1, x,t independent Haar variables on R/Z, and arbitrary
  real delta_0,...,delta_3, every atom of
  XOR_(j=0)^3 c_d(x+j t+delta_j) has probability at most (7/9)^d,
  where c_d is the vector of the first d ternary digit parities.
  In particular the depth-six bound is 117649/531441<1/3.
  The same bound holds after adding finitely many forms
  3a_i x+3b_i t+eta_i with a_i,b_i integers and arbitrary real eta_i.
  This is a Haar two-torus statement, not a short actual-clock estimate.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T14:45:00Z
updated: 2026-10-28T14:53:02Z
---

# A digit bound for four affine progression forms

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4581_affine_four_term_progression_digit_bound/_proof|_proof]]: A nine-preimage carry calculation bounds every parity-code atom of four affine progression forms on the full two-torus.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [complete argument](_proof.md) proves the stated
scope; the actual growing-support clock estimate and the original integer
certificate supplier remain open.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/resonance_components|The resonance account explains the application and its missing comparison]].

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py
```

The deterministic evidence recomputes the finite carry counts, correlation
integrals, model fibers and original-source controls. Infinite implications
are the written arguments; finite tests do not supply their open hypotheses.

## Roadmap

The displayed statement is proved at author standing; nothing in it is open. The actual growing-support clock estimate and the original integer certificate supplier remain open in the linked resonance account.
