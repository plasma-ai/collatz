---
name: theory/g2_divergence/L4355_prime_tick_integral_transport
title: "Backward odd ticks and complete common content"
desc: "Backward odd-tick alignment gives exact ternary divisibility only with integral history; joint forward and backward gains occur as full prefix content."
tags: []
sources: []
id: L4355
statement: |
  Let z_t=x_t+1 on one positive integer shortcut orbit. For ends t_i
  with at least k preceding odd steps, let G_i(0)=0, let G_i(h) be the
  distance to the h-th preceding odd step, Gamma_h=max_i G_i(h),
  kappa_(i,h)=2^(Gamma_h-G_i(h)), and d_(i,h)=G_i(h)-G_i(h-1).
  For fixed integers gamma_i,mu put M_h=sum_i gamma_i kappa_(i,h)
  z_(t_i-G_i(h))+mu. Then
  3M_h=2^(Gamma_h-Gamma_(h-1))M_(h-1)+Delta_h, where
  Delta_h=mu(3-2^(Gamma_h-Gamma_(h-1)))
  -sum_i gamma_i kappa_(i,h)(2^d_(i,h)-2).
  If Delta_1,...,Delta_k vanish, then 3^k divides M_0; if a further
  integral odd tick has Delta_(k+1) prime to 3, v_3(M_0)=k.
  If the same coefficients at the same ends also satisfy m forward
  zero defects and an odd next defect, M_0 is nonzero with v_2(M_0)=m.
  In the complete original-seed pair 2^T M_0=A z_0+B, both A and B are
  divisible by 3^k. With full source weight W and gcd(A,B)=2^e h,
  the primitive dyadic surplus is at least m-log_2 W+log_2 h,
  hence at least m+k log_2 3-log_2 W. The ternary gain is counted once.
  Endpoint integrality alone cannot replace integrality of the past.
status: proved
tier: 0
depends_on: [L4350]
created: 2026-10-26T16:20:00Z
updated: 2026-10-26T16:36:48Z
---

# Backward odd ticks and complete common content

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4355_prime_tick_integral_transport/_proof|_proof]]: Backward odd-tick alignment gives exact ternary divisibility only with integral history; joint forward and backward gains occur as full prefix content.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The whole L528 statement remains open.

The [proof](_proof.md) establishes the proposition and its scope.

The dependency [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies forward transport and complete dyadic content accounting]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch records the role of this result and the remaining selected-height gap]].

**How to verify.** Read the proof. Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite inputs and controls]];
the infinite assertions depend on the written proof.

## Roadmap

The stated proposition is proved at author standing. It supplies no uniform
selected-height bound on a hypothetical divergent positive H2 orbit.
