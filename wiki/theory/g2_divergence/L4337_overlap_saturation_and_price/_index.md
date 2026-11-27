---
name: theory/g2_divergence/L4337_overlap_saturation_and_price
title: Exact overlap saturation and failure of unchanged-price transport
desc: |
  Exact overlap saturation and failure of unchanged-price transport.
tags: []
sources: []
id: L4337
statement: |
  For five ordered actual ternary exits of one ordinary positive source z>=2, with raw moment columns
  v_i=(n_i^2,a_i*n_i), let K_D=ker_Z(v_i)_(i in D), delta_D be the gcd
  of its raw two-by-two minors, S=0123, T=1234, I=123, U=01234.
  With zero extensions, [K_U:K_S+K_T]=delta_I*delta_U/(delta_S*delta_T)=J,
  and gcd(J,6)=1. The index of any common rank-two output image of the
  sum inside the union image divides J. For w in K_U the least m>=1
  such that m*w splits is m_S/gcd(m_S,w_0), m_S=delta_I/delta_S;
  it divides J. Its exact least split price is the integer minimum of
  one convex absolute-value sum. Unchanged-price transport is false even
  when J=1 and the output images coincide, including after optimizing
  over every scalar of the primitive output direction. At z=28, exits
  (2,8,10,13,17), shift one, direction
  (-1287086810949,-1165754667124), the least genuine prices are
  223683280136 in K_U and 2202201779720 in the two separately charged
  windows. The bounds use the total initial multiplier A!=0 and nonzero
  output; separate summands may be formally zero.
status: proved
tier: 0
depends_on: [L4333]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:32:04Z
---

# Exact overlap saturation and failure of unchanged-price transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4337_overlap_saturation_and_price/_proof|_proof]]: Exact hypotheses, integer argument and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**Dependency role.** [[theory/g2_divergence/L4333_double_root_exit_kernels/_index|L4333 supplies the actual exit dictionary and its genuine-multiplier constraint]]. The quotient argument and price minimization are supplied here.

**How to verify.** Read [the proof](_proof.md). The exact finite witnesses and arithmetic identities are reconstructed by [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/evidence/_index|the cofinal-bank evidence]]. Finite histories do not establish divergence or replace the universal proof.

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/_index|The quantitative same-source sketch]] still owes useful primitive height. This result does not settle L528.
