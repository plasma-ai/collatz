---
name: theory/models_computation/moving_height_blocks/L9782_native_phase_reduction
desc: |
  L9782: native clock exceptions and the first-block Fourier projection are paid, leaving one explicit signed phase estimate.
tags: []
sources: []
id: L9782
statement: |
  For the moving-height accelerated odd 3x+1 blocks and every h>=71,
  use the source set E_2, core restriction, common-interval word inventory
  Qhat, first-block projection Lhat and signed residual Rhat defined in
  the proof. Put epsilon=2^-44, rho=29/30,
  lambda=(1+sqrt(3))/(2sqrt(2)), W_0=2^(h-1) and
  K_h=(49/18)W_0*rho^(2h). The full two-block weight of actual E_2
  sources whose first endpoint height differs from its homogeneous height
  is less than K_h/128, and 0<=Lhat_core<(3/2)W_0*lambda^(2h).
  Therefore W_core<K_h/128+(1+epsilon)*((3/2)W_0*lambda^(2h)+Rhat_core).
  In particular Rhat_core<=(6/5)W_0*rho^(2h) implies W_core<K_h.
  The sufficient residual estimate is not asserted.
status: proved
tier: 0
depends_on: [L9733, L9777, L9778]
created: 2026-10-29T00:50:00Z
updated: 2026-10-29T00:56:52Z
---

# theory/models_computation/moving_height_blocks/L9782_native_phase_reduction

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_proof|_proof]]: Native odd-lattice strips pay clock changes; first-block congruence projection pays low Fourier conductors.

[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence/_index|evidence/]]: Exact support witnesses, native clock/projection checks, and finite signed-phase construction tests.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
an unbounded native reduction to one signed phase estimate. It does not
prove that estimate, CORE2, relative weighted contraction, or convergence.

For h>=71 put rho=29/30, epsilon=2^-44,
lambda=(1+sqrt(3))/(2sqrt(2)), W_0=2^(h-1), and
K_h=(49/18)W_0 rho^(2h). Let E_2(h) contain the odd originals of height h
whose first two moving-height block endpoints are at least the original.
The core has first-h-bit odd count k satisfying
100k<99h and (2^44+1)3^(k+1)>2^(h+45).

The proof defines the auxiliary common-interval word inventory Qhat,
its exact projection Lhat onto the first-block congruence, and the signed
residual Rhat=Qhat-Lhat. Every good native core source embeds in that
inventory; exceptional sources where carry changes the first endpoint
height have full two-block weight below K_h/128. Also
Lhat_core<(3/2)W_0 lambda^(2h). Consequently

    W_core < K_h/128 + (1+epsilon)[(3/2)W_0 lambda^(2h)+Rhat_core].

In particular Rhat_core<=(6/5)W_0 rho^(2h) would prove CORE2,
W_core<K_h. This is a conditional implication with an open premise.

**Dependency roles.**
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|The sharp clock carry bound]]
locates the exceptional original-source strips.
[[theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_index|The local carry corollary]]
gives epsilon on both actual surviving blocks.
[[theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_index|The native first-parity bijection]]
pays the low-conductor projection. None supplies a fresh conditional
law for the actual second block.

**Verification.** Author-recorded proofs and
[evidence](evidence/_index.md), with exact integer/rational checks and
finite construction tests. No independent review or formal verification.

## Roadmap

The reduction is proved. The
[[research/moving_height_block_potential/native_phase|signed high-conductor construction]]
retains exact carry phases and common intervals; its uniform residual
bound is open. The separate relative continuation through later
boundaries in the
[[research/moving_height_block_potential/weighted_population|weighted convergence sketch]]
is also open. An absolute two-block bound does not supply that iteration.
