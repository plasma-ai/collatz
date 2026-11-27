---
name: theory/g0_cycles/L10325_window_product_surrogate/_refutation
desc: A genuine ordinary prefix from 31 makes one factor too large in an all-steep rational cycle.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:45:01Z
---

# theory/g0_cycles/L10325_window_product_surrogate/_refutation

***

**Verification record.** Author-recorded exact computational refutation;
no independent review or ordinary cycle counterexample is claimed.

Use the exact word stored at key `product_counterexample.word` in
`wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/assets/words.json`. It has
$(K,E,t)=(306,485,18)$, distinct rational unit-cycle values above one,
and only one homogeneous record, phase zero, which is steep.
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|the exact retained evidence]] reconstructs these facts from the exponent list.

The first 18 exponents are the literal ordinary prefix from 31, which
does not hit one. Its least source is 31, already at least five and
nonzero modulo three, so $r_0^*=31$. Exact integer comparison gives

$$
94\cdot3^{306}>93\cdot2^{485},
\qquad \rho\left(1+\frac1{3\cdot31}\right)>1.
$$

Every other product factor is greater than one. This refutes the claim.
The rational cycle nevertheless has 38 literal-window source violations,
starting at phase one. Thus the full simultaneous-window supplier remains
open. The failed product combines necessary local lower bounds without
retaining their joint feasibility at the actual rational vertices.
