---
name: theory/g0_cycles/L10325_window_product_surrogate
desc: Refuted uniform product bound using the least literal sources that avoid one and multiples of three.
tags: []
sources: []
id: L10325
statement: |
  For every simple positive rational unit cycle with all y_i>1 that
  is steep at every homogeneous record in the sense of L2626, put
  rho=3^K/2^E, H=K/[3*(1-rho)] and t=ceil(log2 H)+1. For each cyclic
  t-window V_i let r_i^* be the least positive ordinary integer source
  following exactly V_i that is at least five, is not divisible by three,
  and whose t-step path does not reach one. Then
  rho*product_i(1+1/(3*r_i^*))<=1.
status: refuted
tier: 0
depends_on: [L2626]
created: 2026-10-28T11:45:01Z
updated: 2026-10-29T13:56:06Z
---

# theory/g0_cycles/L10325_window_product_surrogate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10325_window_product_surrogate/_refutation|_refutation]]: A genuine ordinary prefix from 31 makes one factor too large in an all-steep rational cycle.

***

**Standing.** Author-recorded refutation, tier 0. The
[refutation](_refutation.md) retains a 306-letter rational word whose
genuine ordinary prefix from 31 already violates the bound in one factor.
It is not the counterexample refuting the literal-window claim L10323.

**Dependency role.** [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 supplies the all-record steepness convention]].

## How to verify

Run [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|the exact retained evidence]] from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/main.py
```

## Roadmap

The product bound is false. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/constructions|conditional implication to an ordinary flat record]]
explains its intended role and its equality case. A repair must retain
the compatibility discarded by independent local factors.
