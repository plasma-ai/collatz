---
name: theory/g2_divergence/L4338_pd_digit_source_roots
title: Pd digit roots and the complete initial prefix kernel
desc: |
  Pd digit roots and the complete initial prefix kernel.
tags: []
sources: []
id: L4338
statement: |
  Let z>=2 generate the positive ternary shortcut orbit in shifted coordinates,
  P_t=(a_t,E_t), P_t(z)=2^t z_t. At a pd time T with y=z_T and e=v2(y)>=1,
  let H be the binary length of y. There is a genuine source root R_0,
  an integer combination of P_T,...,P_(T+H), equal to a_T(1,-z), whose
  original coefficient l1 cost is at most 1+2H(2^G-1), where
  G=floor((2H+3e+5)/5). The root, all adjacent contracting-deposit carries,
  and all expanding-step relations in that window form a saturated integer
  basis of the complete initial evaluated kernel, of rank H.
  The carries alone with an odd multiple of R_0 always first fail at shift 1;
  this last assertion does not extend to the complete kernel.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:48:26Z
---

# Pd digit roots and the complete initial prefix kernel

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4338_pd_digit_source_roots/_proof|_proof]]: Exact argument, full coefficient accounting and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4338_pd_digit_source_roots/_proof|the complete proof and its control scope]]. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/_index|The finite evidence]] reconstructs the stated witnesses from exact inputs. It does not establish divergence or replace the universal argument.

## Roadmap

The stated lemma is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/_index|The same-source supplier sketch]] still owes useful primitive height and does not settle L528.
