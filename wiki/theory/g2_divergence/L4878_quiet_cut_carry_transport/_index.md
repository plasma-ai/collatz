---
name: theory/g2_divergence/L4878_quiet_cut_carry_transport
title: "A carry at one quiet cut controls the complete future"
desc: "Conditional on the fixed expanding-phase theorem, bounded lag gives a complete depth-envelope bound from the present carry; cofinal quiet-cut payment suffices for half-source H2 transport."
tags: []
sources: []
id: L4878
statement: |
  Assume the finite-place rational Subspace Theorem premise of L4864.
  For shortcut 3x+1, let n>=3 be an odd ordinary integer, h=(n-1)/2,
  X_t=T^(t+1)(n), Y_t=T^t(h), a_t=s_n(t+1)-s_h(t),
  q_t=3^max(-a_t,0), p_t=3^max(a_t,0),
  c_t=q_t(X_t+1)-p_t(Y_t+1), and
  D_z(t)=sup_(u>=0)[3 v2(T^(t+u)(z)+1)-2u].
  Suppose |a_t|<=K for all t>=t0, where K is a nonnegative integer.
  Put V_t=3^K c_t/q_t and G_K=(3^(2K)+3^K)/2.
  There are finite nonnegative constants A_K,L_K depending only on K
  such that for every t>=t0,
  D_h(t)<=max{D_n(t+1)+5L_K,
  3A_K+(33/10)log2(|V_t|+2G_K+1)}.
  L_K is effectively enumerable; A_K is not made effective here.
  Thus if n diverges and there are cofinal actual cuts t_i with both
  D_n(t_i+1)<=W and |c_(t_i)|<=B for fixed finite W,B,
  then the same smaller positive ordinary h diverges and is H2.
  No all-clock carry bound or such quiet-cut selection is asserted.
status: proved
tier: 0
depends_on: [L4506, L4864, L4873]
created: 2026-10-27T23:20:00Z
updated: 2026-10-28T03:46:07Z
---

# A carry at one quiet cut controls the complete future

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4878_quiet_cut_carry_transport/_proof|_proof]]: Uniform delay to a lock, positive-center conjugations for both carry signs, and a strict ternary discount bound for the entire future.

[[theory/g2_divergence/L4878_quiet_cut_carry_transport/evidence/_index|evidence/]]: Both signs of the fixed-phase conjugation, complete central lock sets for K through three, all-sign scaled updates on complete ordinary histories, and signed and quinary controls.

***

**Standing.** Author-recorded conditional theorem, tier 0. The imported
premise remains exactly that of
[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_index|L4864]].
There is no new source-fidelity verdict, independent tier, effective
phase constant or L528 proof.

**Dependency roles.** The [proof](_proof.md) applies L4864 separately
inside each companion odd run, with fixed positive centers and ordinary
integer endpoints after an explicit change of coordinates.
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|L4873]]
supplies only divergence transfer under bounded lag.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
identifies a cofinally bounded complete envelope with H2.

## Roadmap

The stated conditional consumer is proved. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|original-source continuation]]
can use bounded carry at cofinal cuts where the input's complete
envelope is bounded. The
[[theory/g2_divergence/L4884_returning_carry_h2_transport/_index|last-departure refinement]]
shows that cofinal bounded carry visits at arbitrary clocks already
suffice under the same phase premise. It supplies no such recurrence.
The stronger
[[theory/g2_divergence/L4874_half_source_normalized_price/_index|all-clock normalized price]]
would suffice but remains open. Unbounded recurrent lags and either
escaping-lag branch are outside the theorem. No strict comparison of
the remaining supplier with L528 has been established.

## How to verify

Read the full [proof](_proof.md), especially both signs of the phase
conjugation, the locking case and the supremum over all future times.
From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4878_quiet_cut_carry_transport/evidence/main.py
```

The [[theory/g2_divergence/L4878_quiet_cut_carry_transport/evidence/_index|finite evidence]]
checks those new identities and ordinary-source controls. It does not
compute the ineffective constant or prove the quiet-cut supplier.
