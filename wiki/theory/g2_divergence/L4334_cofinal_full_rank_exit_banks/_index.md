---
name: theory/g2_divergence/L4334_cofinal_full_rank_exit_banks
title: Cofinal full-rank exit banks under divergence
desc: |
  Cofinal full-rank exit banks under divergence.
tags: []
sources: []
id: L4334
statement: |
  Let z>=2 be one ordinary positive source for the shifted shortcut map
  z -> 3z/2 when even and z -> (z+1)/2 when odd, and assume z_t tends to infinity.
  Inside every cofinal set of actual exits following an even branch, and beyond
  any time cutoff, there are three-exit genuine double-root kernels with a
  nonzero first changed-shift evaluation. There are also four-exit banks for
  which the image of the full integer kernel of the two moment rows (n_i^2)
  and (a_i*n_i) at k=min(u_i-T_i) has rank two. Here 2^T_i*z_T_i=a_i*z+E_T_i,
  b_i=E_T_i-2^T_i, n_i=a_i*z+b_i=2^u_i*q_i, c_i=-n_i-b_i*z_T_i,
  and W_ij=a_i*b_j-a_j*b_i. If the minimum k is unique at i, the image index
  is abs(z*c_i*2^u_i*(2*q_i+1)*V_i)/delta, where V_i is the product of W_jl
  over the other three indices and delta=gcd_(j<l)(n_j*n_l*W_jl).
  The first Smith invariant of each selected image has dyadic valuation v2(z).
  The selection gives genuine initial forms and nonzero first failures but no
  bound on odd content, original-prefix price or primitive height.
status: proved
tier: 0
depends_on: [L4333, L4332, L4315]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:32:04Z
---

# Cofinal full-rank exit banks under divergence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4334_cofinal_full_rank_exit_banks/_proof|_proof]]: Exact hypotheses, integer argument and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**Dependency roles.** [[theory/g2_divergence/L4333_double_root_exit_kernels/_index|L4333 supplies the double-root rows and branch-change identity]]; [[theory/g2_divergence/L4332_saturated_overlap_precision/_index|L4332 supplies the saturated image determinant formula]]; [[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_index|L4315 supplies the permitted shallow-pd exit set in the bounded-depth application]].

**How to verify.** Read [the proof](_proof.md). The exact finite witnesses and arithmetic identities are reconstructed by [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/evidence/_index|the cofinal-bank evidence]]. Finite histories do not establish divergence or replace the universal proof.

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/_index|The quantitative same-source sketch]] still owes useful primitive height. This result does not settle L528.
