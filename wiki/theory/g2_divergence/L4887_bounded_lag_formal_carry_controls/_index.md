---
name: theory/g2_divergence/L4887_bounded_lag_formal_carry_controls
title: "Bounded-lag formal controls with escaping integer carry"
desc: "An exact finite controller gives zero-defect square-root carry escape and nonzero-defect exponential escape; ordinary infinite realization remains separate."
tags: []
sources: []
id: L4887
statement: |
  Consider the half-source carry transducer of L4873, starting at
  (a,c)=(1,0), with chosen output bits e and forced input bits
  f=(e+c) mod 2. Put p=3^max(a,0), q=3^max(-a,0),
  E=c/q, P_Z(t)=3^(number of Z ones before t)/2^t, G=P_X,
  tau_Z(t)=sum_(u>=t, Z bit at u is zero) P_Z(t)/P_Z(u), and
  Delta=lim_t E_t/G_t when the limit exists.
  There is an infinite formal path with a_t in {-5,-4,-3} and
  c_t<0 on a tail, |c_t|=Theta(sqrt(t)), log G_t=Theta(sqrt(t)),
  sum_t 1/G_t<infinity, Delta=0, and tau_X(t),tau_Y(t)->infinity.
  Its inward sum sum_t max(0,-J_t/c_t), with
  J_t=q_t(1-f_t)-p_t(1-e_t), diverges on its nonzero tail.
  A second path from the same initial state has a_t eventually in
  {-5,-4,-3}, negative exponential carry escape and Delta<0.
  Both paths have eventually bounded
  odd runs (at most 12 for X and 16 for Y), hence formal H2 on
  both tracks, and admit positive divergent distinct real affine
  shadows with finite positive normalized completions. For the
  second path their completion ratio can lie strictly between 1 and 3.
  These are formal paths with integer carry, not asserted infinite
  orbits of positive ordinary integers.
status: proved
tier: 0
depends_on: [L4873]
created: 2026-10-28T05:50:00Z
updated: 2026-12-09T08:08:24Z
---

# Bounded-lag formal controls with escaping integer carry

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_proof|_proof]]: Residue lifting, positive block forcing, and feedback estimates for formal integer carries.

[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/controls|controls]]: A post-bit valuation record, two actual unequal windows, and exact bounded preparation exclusions, with their ordinary and formal scopes separated.

[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/_index|evidence/]]: Exhaustive finite certification, whole-prefix ordinary replay, and bounded preparation searches.

***

**Standing.** Author-recorded, tier 0. The theorem refutes carry-only
suppliers in the enlarged formal system. It neither refutes L528 nor
provides the divergent non-H2 companion of a least bad ordinary source.

**Dependency role.**
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|The half-source recurrence]]
supplies the literal parity and integer-carry interface. Its ordinary
divergence-transfer assertion is not needed for this construction.

The [proof](_proof.md) reduces the control assertion to an exhaustive
finite certificate and then proves the infinite conclusions analytically.
The [ordinary and preparation controls](controls.md) retain the complete
prefixes, the source cost of extending a prefix, and exact finite exclusions.
The [evidence](evidence/_index.md) checks the certificate and those controls.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|ordinary-source argument]]
uses this obstruction to distinguish its open cumulative source budget
from a bound on the freely controlled carry system. Both completion-defect
cases and the unbounded-lag branches remain open there.

## How to verify

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/main.py`.
The checks use exact integers and fractions; displayed potential decimals
are descriptive only. No finite replay is used to infer an ordinary
infinite source or an infinite exclusion.

## Roadmap

The stated formal carry-system escape controls are closed at author standing (tier 0; no independent review or Lean formalization). Closing the cumulative ordinary-source budget, completion-defect cases, and unbounded-lag branches in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|the carry-locking argument]] remains open.
