---
name: theory/g2_divergence/L4767_exact_power_pair_loss
title: "Unbounded pair loss on literal exact-power boundaries"
desc: "A nondegenerate three-term bank on actual Z_a boundaries has arbitrarily more dyadic precision than every two-term subsum."
tags: []
sources: []
id: L4767
statement: |
  For every n,p>=1 there are arbitrarily large a>=6 with a=1 mod 5
  such that Z_a=7*(3^(3a+2)-1)/22 has the literal accepted future
  3^n 2^p with terminal depth three. Put k=3a+2 and y=f_3^n(Z_a).
  For the three positive terms A=7*3^(k+3n), B=9*3^(3n),
  C=72*2^(4n), their sum equals 22*2^(4n)*(y+4), has
  v_2(A+B+C)=4n+3p+3, and their pair valuations are
  v_2(A+B)=4n+3 and v_2(A+C)=v_2(B+C)=0.
  Thus every pair loses at least 3p bits although no nonempty subsum
  vanishes. Each certificate uses the same original a at every cut;
  no fixed a realizing an infinite word is asserted.
status: proved
tier: 0
depends_on: ["L1023"]
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T19:19:58Z
---

# Unbounded pair loss on literal exact-power boundaries

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4767_exact_power_pair_loss/_proof|_proof]]: Literal future cylinders, dyadic lifting and an exact three-term identity show the loss 3p at one fixed source.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
constructs the exact power and retains its full literal word.
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023 supplies the canonical past and first-boundary scope of the admissible Z_a family]].

## Roadmap and verification

This disproves the pair-as-small-perturbation step; it does not refute
the original power-specific separation target. The
[[theory/g2_divergence/L4766_fixed_run_bank_height/_index|complete ordered-bank theorem]] keeps all terms and
has a fixed-run scope. Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/evidence/_index|exact power, nonpower, periodic and census checks]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/_index|research sketch]] retains the uniform and H2 gaps.
