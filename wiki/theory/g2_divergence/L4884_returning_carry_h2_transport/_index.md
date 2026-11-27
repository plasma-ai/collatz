---
name: theory/g2_divergence/L4884_returning_carry_h2_transport
title: "Returning carry transfers the complete H2 envelope"
desc: "A last-departure selection aligns cofinal bounded carry visits with bounded complete input depth, under the fixed-phase premise."
tags: []
sources: []
id: L4884
statement: |
  For shortcut 3x+1, let n>=3 be an odd ordinary integer, h=(n-1)/2,
  X_t=T^(t+1)(n), Y_t=T^t(h), a_t=s_n(t+1)-s_h(t),
  p_t=3^max(a_t,0), q_t=3^max(-a_t,0), and
  c_t=q_t(X_t+1)-p_t(Y_t+1), where s counts preceding odd steps.
  Suppose |a_t|<=K eventually for a fixed nonnegative integer K.
  Assume precisely the rational Subspace Theorem premise of L4864
  used in L4878. If n has H2 and liminf_t |c_t| is finite,
  then h has H2. If n also diverges, h diverges.
  Consequently a least ordinary divergent H2 source with eventually
  bounded half-source lag must satisfy |c_t| -> infinity, conditional
  on that same phase premise. No completion equality is assumed.
status: proved
tier: 0
depends_on: [L4864, L4873, L4878, L4506]
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:46:07Z
---

# Returning carry transfers the complete H2 envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4884_returning_carry_h2_transport/_proof|_proof]]: A complete-envelope selection proof retaining both carry signs, all intervening clocks and the original half-source.

[[theory/g2_divergence/L4884_returning_carry_h2_transport/evidence/_index|evidence/]]: Complete ordinary histories and last-departure interfaces.

***

**Standing.** Conditional author proof, tier 0. The imported phase
premise retains exactly its stated scope and has no new verification here.

**Dependency roles.**
[[theory/g2_divergence/L4878_quiet_cut_carry_transport/_index|The quiet-cut transport theorem]]
supplies its local nonlocking-run estimate, forward carry bound and final
complete-envelope consumer. Its number-theoretic input is exactly
[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_index|the fixed-phase premise]].
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|The half-source recurrence]]
supplies the native transition and bounded-lag divergence transfer.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|The complete-envelope criterion]]
identifies H2 with a finite lower limit of the depth envelope.

## Roadmap

The [proof](_proof.md) establishes the conditional implication. It removes
the need to supply bounded carry and quietness at the same clocks.
It does not supply cofinal bounded carry visits. Carry escape, nonzero
completion defect and all unbounded-lag cases remain open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|original-source argument]].

## How to verify

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4884_returning_carry_h2_transport/evidence/main.py`.
The [evidence](evidence/_index.md) checks the exact interfaces and complete
depths on specified convergent ordinary histories. It neither evaluates
the ineffective phase constant nor proves an infinite occurrence statement.
