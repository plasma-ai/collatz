---
name: theory/g2_divergence/L4894_one_signed_lag_run_prices
title: "One-signed lag mass and the price of an odd run"
desc: "Exact one-sign comparisons, a start-of-run carry bound, and excursion counterexamples retain the missing ordinary-source preparation budget."
tags: []
sources: []
id: L4894
statement: |
  Use the ordinary half-source pair X_t=T^(t+1)n, Y_t=T^t((n-1)/2),
  lag a_t, carry c_t and multiplier G_t of L4893. If both tracks
  diverge, Delta=0, and eventually 1<=a_t<=K or -K<=a_t<=-1,
  then cofinally bounded carry is equivalent to cofinally bounded
  Phi_t=sum_(v>=1)G_t/G_(t+v). If Phi_t tends to infinity, |c_t|
  is comparable to Phi_t and eventually has the lag's sign.
  Suppose Y is odd for H steps from s, all endpoint lags satisfy
  |a|<=K, and c_(s+i) is nonzero for 0<=i<H. If r of these
  X steps are even, then r<=2K and
  |c_s|+3^K >= 2^((H+1)/(2^(r+1)-1)-1).
  If a complete input quiet cut satisfies D_X(tau)<=M, a finite
  Y-odd run at s=tau+u of length d and score N=3d-2u>M has
  v2(c_s)=d_X(s)<d and no carry lock at any integer i<(N-M)/5.
  These facts give unbounded carry along a bounded-lag H2/H1 pair,
  but no cofinal bounded-carry supplier or preparation upper budget.
  Successive zero-lag visits obey the exact affine product identity
  in the proof. An integer-carry cycle has constant nontrivial
  excursion factor 8/9; hence product decay need not force factors
  at most 1/2 in magnitude or excursion parameters tending to zero.
  The attached negative-band constructions and ordinary histories
  are finite controls, not an infinite ordinary occurrence theorem.
status: proved
tier: 0
depends_on: [L4873, L4887, L4890, L4893]
created: 2026-10-28T14:20:00Z
updated: 2026-10-28T14:34:30Z
---

# One-signed lag mass and the price of an odd run

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4894_one_signed_lag_run_prices/_proof|_proof]]: The run-start price pays for intervening multipliers; the return product retains its full signed logarithmic budget.

[[theory/g2_divergence/L4894_one_signed_lag_run_prices/controls|controls]]: A finite repair reaches burst length twenty-five, while every nested ordinary source increases and its fixed continuation fails the next prescription.

[[theory/g2_divergence/L4894_one_signed_lag_run_prices/evidence/_index|evidence/]]: Recompute complete finite searches, all original lifts, complete ordinary futures, run prices and excursion controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
one-sign comparison, the run-start price and the exact excursion identity.
The [controls](controls.md) retain a complete finite preparation search,
one 702-bit ordinary source, its complete futures and its original lifts.
Neither the source-conditioned preparation budget nor L528 is settled.

**Dependency roles.**
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|L4873's integer-carry interface]]
supplies the deterministic half-source recurrence.
[[theory/g2_divergence/L4893_signed_lag_mass_decomposition/_index|L4893's completed signed mass]]
supplies the infinite identity only for two divergent ordinary tracks.
[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_index|L4887's formal controller]]
supplies the finite negative-tail control and entry word.
[[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/_index|L4890's quiet-block argument]]
supplies the complete-future comparison used in the conditional extension
criterion. Formal controls and the convergent ordinary control have separate
logical scopes.

## Roadmap

An H1 companion forces a large carry during a quiet input window, including
the weaker proved price at the beginning of its odd run. This is a lower
bound. The open step is an upper or inward budget for the following
preparation, with its entire original multiplier retained. The exact
zero-lag product instead requires a sourcewise logarithmic budget.
Neither estimate follows from the finite controls. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|whole-source argument]]
keeps nonzero defect, unbounded lag and the periodic companion separate.

## How to verify

Read the proof and controls, then run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4894_one_signed_lag_run_prices/evidence/main.py

The [evidence description](evidence/_index.md) records the exact finite
scope and required assets. All checks remain active under optimization.
