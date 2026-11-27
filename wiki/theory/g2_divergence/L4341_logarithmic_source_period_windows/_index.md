---
name: theory/g2_divergence/L4341_logarithmic_source_period_windows
title: Logarithmic windows for an odd source-period image
desc: |
  Logarithmic windows for an odd source-period image.
tags: []
sources: []
id: L4341
statement: |
  Let y>=2 be a state of an ordinary positive ternary shortcut orbit,
  H its binary length, n>=1, N=2^(n-1), and S*=2^(N+1)(H+n+3N).
  Either the inspected orbit segment enters an actual cycle of period at
  most N, or there are n pairs 0<=u_i<v_i<=S* with matching length-(n-1)
  branch words such that the periods D_ji=3^e_i*z_(u_i+j)-2^d_i*z_(v_i+j),
  0<=j<n, form an odd determinant matrix. Here d_i=v_i-u_i and e_i
  counts expanding branches between u_i and v_i. These are exact simultaneous
  source-null circuits. They give an odd genuine n-row zero bank with fully
  paid original cost bounded by n!*3^(nS)+2n*n!*(3/2)^(n-1)*3^((n+1)S)*(y+1)
  for some S<=S*. No useful precision-minus-height estimate is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:48:26Z
---

# Logarithmic windows for an odd source-period image

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4341_logarithmic_source_period_windows/_proof|_proof]]: Exact argument, full coefficient accounting and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4341_logarithmic_source_period_windows/_proof|the complete proof and its control scope]]. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/_index|The finite evidence]] reconstructs the stated witnesses from exact inputs. It does not establish divergence or replace the universal argument.

## Roadmap

The stated lemma is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/_index|The same-source supplier sketch]] still owes useful primitive height and does not settle L528.
