---
name: theory/g2_divergence/L4886_nonzero_carry_potential_return
title: "Nonzero common odd segments force large completed potentials"
desc: "The zero-defect potential bound requires nonzero carry; locking delay supplies that selection on the bounded-lag least-bad branch."
tags: []
sources: []
id: L4886
statement: |
  For shortcut 3x+1 and an odd ordinary n>=3, let
  X_t=T^(t+1)(n), Y_t=T^t((n-1)/2) both diverge. Let a,p,q,c
  be the lag and carries defined in L4873. Suppose |a_t|<=K on a
  tail for a fixed integer K>=0 and the completed defect Delta of
  L4880 is zero. For either track x let P_t be its multiplier
  from clock zero, Lambda_x=lim_t (x_t+1)/P_t, and
  tau_x(t)=P_t Lambda_x-(x_t+1). At any common odd segment of
  length j within that tail and starting with c!=0, its endpoint e satisfies
  max(tau_X(e),tau_Y(e))>=3^j/(2*3^K).
  For a track attaining that bound, putting A=x_e+1 gives
  sum_(i>=e, x_i even) A/(x_i+1)>=A*tau_x(e)/(A+tau_x(e))
  >=min(A,tau_x(e))/2.
  If n is a least divergent H2 source with eventually bounded lag,
  such nonzero common odd segments have unbounded lengths and
  cofinal starting clocks. Their selection uses the elementary
  locking-delay lemma of L4878, not its Subspace Theorem premise.
status: proved
tier: 0
depends_on: [L4873, L4878, L4880, L4506]
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:57:14Z
---

# Nonzero common odd segments force large completed potentials

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4886_nonzero_carry_potential_return/_proof|_proof]]: Integrality turns a common odd segment into a large residual, while a finite locking delay excludes zero carry on offending runs.

[[theory/g2_divergence/L4886_nonzero_carry_potential_return/evidence/_index|evidence/]]: Exact periodic zero-carry potential control.

***

**Standing.** Author-recorded, tier 0. Large future potential is not
a return below the original source, and does not prove L528.

**Dependency roles.**
[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|Ordinary completion]]
supplies the finite potentials and their zero-defect identity.
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|The carry recurrence]]
supplies common-odd transport and bounded-lag divergence transfer.
Only the elementary finite locking-delay portion of
[[theory/g2_divergence/L4878_quiet_cut_carry_transport/_index|the run analysis]]
is used in selecting nonzero segments.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|The full-envelope H2 criterion]]
separates the quiet input from the divergent non-H2 companion.

## Roadmap

The [proof](_proof.md) repairs the nonzero-carry selection. An exact
formal zero-carry control shows why that hypothesis cannot be dropped.
The remaining open link is to turn large completed potential into a
paid original operation or a forbidden return; no such conversion follows
from the stated weighted sum. See the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|sourcewise continuation]].

## How to verify

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4886_nonzero_carry_potential_return/evidence/main.py`.
The [evidence](evidence/_index.md) computes the periodic formal control
with exact fractions. It asserts no ordinary realization of its infinite word.
