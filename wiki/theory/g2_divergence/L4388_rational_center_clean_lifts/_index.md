---
name: theory/g2_divergence/L4388_rational_center_clean_lifts
title: "Uniform clean margins at rational periodic centers"
desc: "Positive integer lifts of a negative nonintegral rational center have a uniform finite-horizon residue margin, with their full certificate price retained."
tags: []
sources: []
id: L4388
statement: |
  Let a shortcut parity word w of length L have z-coordinate transport
  2^L z'=Pz+E, P=3^O>2^L, E>0. Write its fixed point as -a/b in lowest
  terms, a,b>0, and its periodic phases as -a_j/b. For an integer r>=1 let a positive
  integer z_0>=2 satisfy b z_0+a=C 2^(rL). Its first rL branches are w^r,
  and b z_t+a_(t mod L)=C 2^(rL-t)3^O(t). Put N=rL and
  f_t=(3^O(t)/2^t)(c_N-c_t). At any available residual modulus
  M=3^J>a_(t mod L), 0<=J<=O(t), write r_t=z_t mod M.
  If b>1, then r_t+f_t<(1-1/b)M. If b=1, then r_t+f_t<M.
  Every fixed canonical refinement is eventually available along the
  repeated expanding word. These are finite lifts with varying seeds,
  not a cofinal supplier on one positive integer orbit.
status: proved
tier: 0
depends_on: ['L4387']
created: 2026-10-27T11:13:00Z
updated: 2026-12-04T02:10:50Z
---

# Uniform clean margins at rational periodic centers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4388_rational_center_clean_lifts/_proof|_proof]]: Positive integer lifts of a negative nonintegral rational center have a uniform finite-horizon residue margin, with their full certificate price retained.

***

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed. L528 remains open.

**Dependency roles.** [[theory/g2_divergence/L4387_finite_shadow_scope/_index|L4387]] supplies the finite-horizon identity used for the margin.

The [proof](_proof.md) includes the exact scope and controls.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch records what remains necessary for L528]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the finite domains and arithmetic model]].
The infinite conclusions use the written deductions, not the samples.

## Roadmap

The stated result is complete at author standing. The same-bank cofinal odd-next and selected-height inputs remain open.

- [ ] `depends_on` lists L4387, and Dependency roles says L4387 supplies the
  finite-horizon identity used for the margin. The proof derives the margin
  (R2) from its own identity (R1). It names L4387 once, to compare the
  boundary case b=1 with L4387's horizon comparison. The edge then records
  context. Citing the step that uses L4387's identity, or dropping the edge,
  would close this.
