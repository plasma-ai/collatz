---
name: theory/g2_divergence/L4835_endpoint_pullback_corrector
title: "Exact endpoint pullbacks and integer carries"
desc: "Affine successor equations give a signed endpoint cocycle and integer carry coordinates; distinct positive ternary histories have finite real pullbacks at each fixed time."
tags: []
sources: []
id: L4835
statement: |
  Let x_t be one positive integer history for T_(a,c), with odd a>=3
  and c in {1,-1}, and let o_t count odd steps before t. For 0<=t<=N,
  R_N(t)=2^(N-t)x_N/a^(o_N-o_t)-x_t equals
  c sum_(j<m)2^q_j/a^(j+1), where q_j are the odd offsets in [t,N)
  and m=o_N-o_t. It satisfies R_N(t+1)=R_N(t)/2 on an even step,
  R_N(t+1)=a R_N(t)/2-c/2 on an odd step, and the exact window cocycle.
  The integer e_t=a^o_N R_N(t) is divisible by a^o_t, and
  a^o_N x_t=x_N a^o_t 2^(N-t)-e_t. For an infinite history the
  2-adic sum S_2=sum_(odd t) c 2^t/a^(o_t+1) satisfies n+S_2=0.
  For a distinct positive ternary history, gamma_t=3^o_t/2^t and
  sigma_t=x_t/gamma_t satisfy sigma_t increasing to sigma_infinity<infinity;
  R_N(t) increases to gamma_t(sigma_infinity-sigma_t) for each fixed t.
  Moreover gamma_t/gamma_s tends to zero as s tends to infinity at fixed t.
  No uniform rate or uniform bound in t is asserted.
status: proved
tier: 0
depends_on: [L4833]
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:23:38Z
---

# Exact endpoint pullbacks and integer carries

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4835_endpoint_pullback_corrector/_proof|_proof]]: Author proof of L4835: Affine successor equations give a signed endpoint cocycle and integer carry coordinates; distinct positive ternary histories have finite real pullbacks at each fixed time.

***

**Standing.** Author-recorded proof, tier 0. All finite identities require the actual successor equations. The real convergence assertion uses [[theory/g2_divergence/L4833_integer_window_and_shell_bounds/_index|L4833's summable reciprocal bound for distinct positive ternary histories]].

The initial integer n stays fixed. The identity at the 2-adic place does not identify the real sum with -n. Neither a small phase error nor a uniform contraction follows; [[theory/g2_divergence/L4836_corrector_smallness_controls/_index|the exact controls distinguish these assertions]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/evidence/_index|evidence reconstructs the endpoint cocycles and integer carries on 22,491 finite windows]], including signed and quinary histories and a forcing-failing tape.

## Roadmap

The stated carry identities and conditional real convergence are proved at author standing. Their use in a permanent density payment remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/_index|The signed residue construction states the remaining payment and its controls]].
